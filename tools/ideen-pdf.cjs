// Erzeugt für jede ausgearbeitete Unterrichtsidee (mit Leitfrage und Ablauf) eine PDF zum Herunterladen
// in unterrichtsideen/<titel>.pdf. Inhalt und Gestaltung entsprechen dem Druckblatt der Idee.
// Aufruf im Hauptordner: node tools/ideen-pdf.cjs
// Braucht Playwright mit Chromium (nur zum Erzeugen). Nach jeder Änderung an einer ausgearbeiteten Idee neu ausführen.
const http = require('http');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const { chromium } = require('playwright');

const WURZEL = path.resolve(__dirname, '..');
const ZIEL = path.join(WURZEL, 'unterrichtsideen');
const TYP = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.woff2': 'font/woff2', '.svg': 'image/svg+xml' };
const lesen = (p) => JSON.parse(fs.readFileSync(path.join(WURZEL, 'data', p), 'utf8'));

const server = http.createServer((req, res) => {
  const p = path.join(WURZEL, decodeURIComponent(req.url.split('?')[0]).replace(/\/$/, '/index.html'));
  if (!p.startsWith(WURZEL) || !fs.existsSync(p) || fs.statSync(p).isDirectory()) { res.writeHead(404); return res.end(); }
  res.writeHead(200, { 'Content-Type': TYP[path.extname(p)] || 'application/octet-stream' });
  fs.createReadStream(p).pipe(res);
});

(async () => {
  const { ausgearbeitet, ideeDatei } = await import(pathToFileURL(path.join(WURZEL, 'assets/js/impuls.js')));
  // Aufträge sammeln: Seite, Druckknopf, Zieldatei. Ideen der gemeinsamen Jgst. 10 nur einmal.
  const auftraege = [];
  const vz = lesen('berufe.json');
  for (const b of vz.berufe.filter((x) => x.datei)) {
    const d = lesen(b.datei);
    const feld = vz.berufsfelder.find((f) => f.id === d.berufsfeld);
    const gs = b.grundstufe ?? feld?.grundstufe;
    const lfs = [...(gs && !d.lernfelder.some((lf) => lf.jgst === '10' && !lf.ausstehend) ? lesen(gs).lernfelder : []), ...d.lernfelder];
    for (const lf of lfs)
      (lf.ideen || []).forEach((i, n) => {
        if (ausgearbeitet(i)) auftraege.push({ titel: i.titel, seite: `#/beruf/${b.id}/lf/${lf.nr}`, knopf: `${lf.nr}|${lf.teil || 0}|${n}`, fuss: d.name });
      });
  }
  for (const a of lesen('gemeinsam.json').allgemeinbildung.filter((x) => x.id && x.datei)) {
    const f = lesen(a.datei);
    for (const m of f.module)
      (m.ideen || []).forEach((i, n) => {
        if (ausgearbeitet(i)) auftraege.push({ titel: i.titel, seite: `#/fach/${a.id}/modul/${m.nr}`, knopf: String(n), fuss: f.name });
      });
  }

  await new Promise((r) => server.listen(0, r));
  const basis = `http://localhost:${server.address().port}/`;
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const fehler = [];
  page.on('pageerror', (e) => fehler.push(e.message));
  fs.mkdirSync(ZIEL, { recursive: true });
  const erzeugt = new Set();
  for (const a of auftraege) {
    const datei = ideeDatei(a.titel);
    if (erzeugt.has(datei)) continue;
    erzeugt.add(datei);
    await page.goto(basis + a.seite);
    await page.waitForSelector('.lf-kopf');
    await page.evaluate(() => document.fonts.ready);
    await page.evaluate((k) => document.querySelector(`[data-druck="${k}"]`).click(), a.knopf);
    await page.emulateMedia({ media: 'print' });
    await page.pdf({
      path: path.join(WURZEL, datei),
      format: 'A4',
      printBackground: true,
      displayHeaderFooter: true,
      headerTemplate: '<span></span>',
      footerTemplate: `<div style="font-size:7.5pt;color:#555;width:100%;padding:0 16mm;display:flex;justify-content:space-between;font-family:sans-serif"><span>Nachhaltig unterrichten · Unterrichtsidee · ${a.titel.replace(/</g, '&lt;')}</span><span>Seite <span class="pageNumber"></span> von <span class="totalPages"></span></span></div>`,
      margin: { top: '15mm', bottom: '18mm', left: '16mm', right: '16mm' }
    });
    await page.emulateMedia({ media: 'screen' });
    console.log(`${datei} erstellt`);
  }
  // Veraltete PDFs (Idee umbenannt oder nicht mehr ausgearbeitet) entfernen.
  for (const f of fs.readdirSync(ZIEL)) {
    const rel = `unterrichtsideen/${f}`;
    if (f.endsWith('.pdf') && !erzeugt.has(rel)) { fs.unlinkSync(path.join(ZIEL, f)); console.log(`${rel} entfernt`); }
  }
  await browser.close();
  server.close();
  if (fehler.length) { console.error(fehler.join('\n')); process.exit(1); }
})();
