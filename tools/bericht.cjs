// Erzeugt für jeden erfassten Beruf die PDF "Nachhaltige Entwicklung im Lehrplan" in berichte/<id>.pdf.
// Aufruf im Hauptordner: node tools/bericht.cjs
// Braucht Playwright mit Chromium (nur zum Erzeugen, nicht für die Website).
// Nach jeder Änderung an den Daten eines Berufs neu ausführen.
const http = require('http');
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const WURZEL = path.resolve(__dirname, '..');
const TYP = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.svg': 'image/svg+xml' };

const server = http.createServer((req, res) => {
  const p = path.join(WURZEL, decodeURIComponent(req.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!p.startsWith(WURZEL) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYP[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});

(async () => {
  await new Promise((r) => server.listen(0, r));
  const basis = `http://localhost:${server.address().port}/`;
  const vz = JSON.parse(fs.readFileSync(path.join(WURZEL, 'data/berufe.json'), 'utf8'));
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const fehler = [];
  page.on('pageerror', (e) => fehler.push(e.message));
  fs.mkdirSync(path.join(WURZEL, 'berichte'), { recursive: true });
  for (const b of vz.berufe.filter((x) => x.datei && x.status !== 'geplant')) {
    await page.goto(`${basis}#/beruf/${b.id}/bericht`);
    await page.waitForSelector('.bericht .br-verlauf');
    await page.evaluate(() => document.fonts.ready);
    const ziel = `berichte/${b.id}.pdf`;
    await page.pdf({
      path: path.join(WURZEL, ziel),
      format: 'A4',
      printBackground: true,
      displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: `<div style="font-size:7.5pt;color:#555;width:100%;padding:0 14mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>Nachhaltig unterrichten · ${b.name.replace(/</g, '&lt;')}</span><span>Seite <span class="pageNumber"></span> von <span class="totalPages"></span></span></div>`,
      margin: { top: '14mm', bottom: '16mm', left: '14mm', right: '14mm' }
    });
    const eintrag = vz.berufe.find((x) => x.id === b.id);
    if (eintrag.bericht !== ziel) console.log(`Hinweis: In data/berufe.json bei ${b.id} "bericht": "${ziel}" eintragen.`);
    console.log(`${ziel} erstellt`);
  }
  await browser.close();
  server.close();
  if (fehler.length) { console.error(fehler.join('\n')); process.exit(1); }
})();
