// Was ist BNE? Begriff, drei Dimensionen (SDG-Wedding-Cake), Gestaltungskompetenz nach de Haan und Handabdruck.
// Angeregt aus dem Kollegium (Dezember 2026). Beide Grafiken sind eigene Entwürfe: Die Schichten des Wedding Cakes
// folgen dem Modell des Stockholm Resilience Centre, die drei Bereiche der Gestaltungskompetenz der BNE-Box der LMU.
// Die Grafiken sind Knöpfe, der Text darunter steht auch ohne Grafik vollständig da und wird ganz gedruckt.
import { esc, SDG, DIMENSIONEN, druckeAnsicht } from './hilfen.js';
import { GK, GK_GRUPPEN } from './impuls.js';
import { alleIdeen } from './ideen-alle.js';

const link = (url, text) => `<a href="${esc(url)}" rel="noopener">${esc(text)}</a>`;
const BNE_BOX = 'https://www.bne-box.lehrerbildung-at-lmu.mzl.lmu.de/bne-kompetenzen/';

// Kurze eigene Erläuterung je Teilkompetenz, auf die Berufsschule bezogen.
const GK_KURZ = {
  1: 'Sachverhalte aus mehreren Blickwinkeln betrachten, zum Beispiel aus Sicht von Betrieb, Beschäftigten, Kundschaft und Menschen in anderen Ländern.',
  2: 'Entwicklungen abschätzen und die Folgen von Entscheidungen über die Zeit beurteilen, zum Beispiel den Energiebedarf über die Nutzungsdauer.',
  3: 'Wissen aus Technik, Wirtschaft, Gesellschaft und Ökologie verbinden, um ein Problem zu lösen.',
  4: 'Gefahren und Unsicherheiten erkennen, gewichten und in Entscheidungen einbeziehen.',
  5: 'Mit anderen Ziele vereinbaren, Aufgaben verteilen und ein Vorhaben gemeinsam umsetzen.',
  6: 'An Entscheidungen in Klasse, Schule, Betrieb oder Gemeinde mitwirken, zum Beispiel in der Jugend- und Auszubildendenvertretung.',
  7: 'Andere informieren und für gemeinsames Handeln gewinnen, ohne sie zu bevormunden.',
  8: 'Widersprüche zwischen Zielen benennen, etwa zwischen Kosten und Umweltwirkung, und begründet abwägen.',
  9: 'Eigene Werte und die anderer erkennen, vergleichen und hinterfragen.',
  10: 'Eigene Vorhaben planen, umsetzen und das Ergebnis überprüfen.',
  11: 'Die Lage benachteiligter Menschen wahrnehmen und Solidarität zeigen.',
  12: 'Gerechtigkeit zwischen Menschen heute und gegenüber künftigen Generationen als Maßstab für Entscheidungen nutzen.'
};

// Erläuterung je Schicht des Wedding Cakes.
const SCHICHT = {
  oeko: 'Die Biosphäre ist die Grundlage: Wasser, Klima, Meere und Landökosysteme. Ohne sie gibt es weder Gesellschaft noch Wirtschaft.',
  sozial: 'Die Gesellschaft baut auf der Biosphäre auf. Zu ihr gehören Grundbedürfnisse wie Ernährung, Gesundheit, Bildung und Energie, aber auch Gleichberechtigung, lebenswerte Städte und Frieden. Dass Energie (SDG 7) hier steht und nicht bei der Wirtschaft, überrascht oft: Das Modell versteht Zugang zu Energie als Grundbedürfnis.',
  oekon: 'Die Wirtschaft steht oben und dient der Gesellschaft: menschenwürdige Arbeit, Innovation und Infrastruktur, weniger Ungleichheit, verantwortungsvoller Konsum und Produktion.'
};

const QUELLEN = [
  'Hauff, V. (Hrsg.) (1987): Unsere gemeinsame Zukunft. Der Brundtland-Bericht der Weltkommission für Umwelt und Entwicklung. Greven: Eggenkamp.',
  'Vare, P.; Scott, W. (2007): Learning for a Change. Exploring the Relationship Between Education and Sustainable Development. Journal of Education for Sustainable Development 1(2), 191 bis 198.',
  `Stockholm Resilience Centre (2016): The SDGs wedding cake (Rockström, J.; Sukhdev, P.). ${link('https://www.stockholmresilience.org/research/research-news/2016-06-14-the-sdgs-wedding-cake.html', 'stockholmresilience.org')}.`,
  `de Haan, G.: Die zwölf Teilkompetenzen der Gestaltungskompetenz. ${link('https://www.globaleslernen.de/sites/default/files/files/link-elements/die_zwoelf_kompetenzen_der_bne_de_haan.pdf', 'globaleslernen.de (PDF)')}.`,
  `LMU München: BNE-Box, BNE-Kompetenzen. ${link(BNE_BOX, 'bne-box.lehrerbildung-at-lmu.mzl.lmu.de')} (Bezeichnungen und Bereiche der Teilkompetenzen, ausführliche Beschreibungen).`,
  `Germanwatch e. V.: Was ist der Handabdruck? ${link('https://www.germanwatch.org/de/handabdruck', 'germanwatch.org/de/handabdruck')} (abgerufen am 12.12.2026). Germanwatch ist eine Nichtregierungsorganisation mit eigenen politischen Positionen.`
];

// ---- Grafik 1: SDG-Wedding-Cake, drei Schichten als Knöpfe ----
function torte() {
  // Von unten nach oben: Biosphäre, Gesellschaft, Wirtschaft. Breite nimmt nach oben ab.
  const lagen = [
    { d: DIMENSIONEN[0], y: 206, b: 300, h: 70 },
    { d: DIMENSIONEN[1], y: 128, b: 236, h: 70 },
    { d: DIMENSIONEN[2], y: 64, b: 168, h: 56 }
  ];
  const mx = 170;
  const schichten = lagen.map(({ d, y, b, h }) => {
    const x = mx - b / 2;
    return `<g class="bne-knopf wc-${d.id}" role="button" tabindex="0" data-ziel="wc-${d.id}" aria-expanded="false" aria-controls="wc-${d.id}">
      <title>${esc(d.lang)}: SDG ${d.sdg.join(', ')}</title>
      <rect x="${x}" y="${y}" width="${b}" height="${h}" rx="14"/>
      <text x="${mx}" y="${y + h / 2 - 6}" class="wc-name">${esc(d.zeichen)} ${esc(d.lang.split(' ')[0])}</text>
      <text x="${mx}" y="${y + h / 2 + 15}" class="wc-sdg">SDG ${d.sdg.join(' · ')}</text>
    </g>`;
  }).join('');
  return `<svg class="bne-grafik wc" viewBox="0 0 340 290" role="group" aria-label="SDG-Wedding-Cake: drei Schichten, eine Schicht wählen">
    <line class="wc-stab" x1="${mx}" y1="30" x2="${mx}" y2="64" aria-hidden="true"/>
    <g class="bne-knopf wc-17" role="button" tabindex="0" data-ziel="wc-17" aria-expanded="false" aria-controls="wc-17">
      <title>Alle Dimensionen: SDG 17</title>
      <rect x="${mx - 46}" y="4" width="92" height="28" rx="14"/>
      <text x="${mx}" y="23" class="wc-sdg">✦ SDG 17</text>
    </g>
    ${schichten}
  </svg>`;
}

function torteTexte() {
  return DIMENSIONEN.map((d) => `<div class="bne-tafel" id="wc-${d.id}" data-gruppe="wc">
      <h3><span aria-hidden="true">${esc(d.zeichen)}</span> ${esc(d.lang)}</h3>
      <p>${esc(SCHICHT[d.id])}</p>
      <ul class="bne-sdg">${d.sdg.map((n) => `<li><span class="sdgn s${n}" aria-hidden="true">${n}</span><span>SDG ${n} ${esc(SDG[n])}</span></li>`).join('')}</ul>
    </div>`).join('') + `<div class="bne-tafel" id="wc-17" data-gruppe="wc">
      <h3><span aria-hidden="true">✦</span> Alle Dimensionen</h3>
      <p>SDG 17 verbindet die Schichten: Die Ziele lassen sich nur in Partnerschaft erreichen, zwischen Staaten, Wirtschaft, Zivilgesellschaft und Bildung.</p>
      <ul class="bne-sdg"><li><span class="sdgn s17" aria-hidden="true">17</span><span>SDG 17 ${esc(SDG[17])}</span></li></ul>
    </div>`;
}

// ---- Grafik 2: Gestaltungskompetenz, drei Blätter um die Lernenden ----
const GK_ID = ['sach', 'sozial', 'selbst'];
function blume() {
  const blatt = 'M170,160 C 58,122 72,6 170,4 C 268,6 282,122 170,160 Z';
  const zeilen = [['Sach- und', 'Methoden-', 'kompetenz'], ['Sozial-', 'kompetenz'], ['Selbst-', 'kompetenz']];
  const blaetter = GK_GRUPPEN.map(([name], k) => {
    const w = k * 120;
    // Mittelpunkt des Blatts für die Beschriftung (unrotiert lesbar).
    const r = 92, rad = ((w - 90) * Math.PI) / 180;
    const tx = 170 + r * Math.cos(rad), ty = 160 + r * Math.sin(rad);
    return `<g class="bne-knopf gk-${GK_ID[k]}" role="button" tabindex="0" data-ziel="gk-${GK_ID[k]}" aria-expanded="false" aria-controls="gk-${GK_ID[k]}">
      <title>${esc(name)}: Teilkompetenzen ${GK_GRUPPEN[k][1].join(', ')}</title>
      <path d="${blatt}" transform="rotate(${w} 170 160)"/>
      ${zeilen[k].map((z, j) => `<text x="${tx.toFixed(1)}" y="${(ty + 5 + (j - (zeilen[k].length - 1) / 2) * 18).toFixed(1)}" class="gk-name">${esc(z)}</text>`).join('')}
    </g>`;
  }).join('');
  return `<svg class="bne-grafik gk" viewBox="0 0 340 320" role="group" aria-label="Gestaltungskompetenz: drei Bereiche, einen Bereich wählen">
    ${blaetter}
    <g class="gk-mitte" aria-hidden="true"><circle cx="170" cy="160" r="38"/><text x="170" y="165">Lernende</text></g>
  </svg>`;
}

function blumeTexte() {
  return GK_GRUPPEN.map(([name, nrs], k) => `<div class="bne-tafel" id="gk-${GK_ID[k]}" data-gruppe="gk">
      <h3>${esc(name)}</h3>
      <ol class="bne-gk">${nrs.map((n) => `<li>
        <span class="im-gk-nr" aria-hidden="true">${n}</span>
        <div><b>${esc(GK[n])}</b><p>${esc(GK_KURZ[n])}</p><div class="bne-ideen noprint" data-gk="${n}"><span class="klein">Ideen werden gezählt.</span></div></div>
      </li>`).join('')}</ol>
    </div>`).join('');
}

// Ideen je Teilkompetenz: Zahl und aufklappbare Liste mit Links.
async function ideenJeKompetenz(main) {
  const gruppen = await alleIdeen();
  for (const el of main.querySelectorAll('.bne-ideen[data-gk]')) {
    const nr = Number(el.dataset.gk);
    const treffer = [];
    for (const { gruppe, ideen } of gruppen)
      for (const x of ideen) {
        const g = (x.idee.gestaltungskompetenz || []).find((y) => Number(y.nr) === nr);
        if (g) treffer.push({ ...x, gruppe });
      }
    el.innerHTML = treffer.length
      ? `<details><summary>${treffer.length} ${treffer.length === 1 ? 'ausgearbeitete Idee' : 'ausgearbeitete Ideen'} fördern diese Teilkompetenz</summary><ul class="gl-ideen">${treffer
          .map((t) => `<li><a href="${esc(t.href)}">${esc(t.idee.titel)}</a> <span class="klein">${esc(t.gruppe)}, ${esc(t.ort)}</span></li>`)
          .join('')}</ul></details>`
      : '<span class="klein">Bisher keine ausgearbeitete Idee.</span>';
  }
}

// Ein Knopf zeigt seine Tafel und blendet die anderen Tafeln derselben Grafik aus.
function grafikVerbinden(main, gruppe, start) {
  const knoepfe = [...main.querySelectorAll(`.bne-knopf[data-ziel^="${gruppe}-"]`)];
  const tafeln = [...main.querySelectorAll(`.bne-tafel[data-gruppe="${gruppe}"]`)];
  const zeigen = (id) => {
    tafeln.forEach((t) => t.classList.toggle('aus', t.id !== id));
    knoepfe.forEach((k) => k.setAttribute('aria-expanded', String(k.dataset.ziel === id)));
  };
  knoepfe.forEach((k) => {
    k.addEventListener('click', () => zeigen(k.dataset.ziel));
    k.addEventListener('keydown', (e) => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        zeigen(k.dataset.ziel);
      }
    });
  });
  zeigen(start);
}

export function bneAnsicht(main) {
  main.innerHTML = `<div class="wrap faq bne-seite">
    <h1>Was ist BNE?</h1>
    <p class="lead">Bildung für nachhaltige Entwicklung (BNE) in Kürze: was nachhaltige Entwicklung meint, welche Dimensionen dazugehören und was Lernende dabei können sollen.</p>
    <p class="noprint"><button type="button" class="knopf" id="drucken">Seite drucken</button></p>

    <section id="bne-begriff">
      <h2>Nachhaltigkeit und Bildung für nachhaltige Entwicklung</h2>
      <div class="faq-a">
      <p><b>Nachhaltigkeit</b> beschreibt ein Ziel: die Bedürfnisse der heutigen Generation decken, ohne die Möglichkeiten künftiger Generationen zu gefährden (Brundtland-Bericht 1987). Sie hat eine ökologische, eine soziale und eine ökonomische Dimension. Die Lehrplanbezüge auf dieser Website zeigen, wo solche Themen im Plan stehen.</p>
      <p><b>Bildung für nachhaltige Entwicklung</b> beschreibt einen Bildungsprozess. Lernende übernehmen nicht ein vorgegebenes Verhalten, sondern verstehen Zusammenhänge, wägen Zielkonflikte ab und entscheiden und handeln begründet selbst. De Haan nennt das Gestaltungskompetenz. Das Wort Entwicklung zeigt: Das Ziel steht nicht ein für alle Mal fest, es wird immer wieder neu ausgehandelt. Der Lehrplan liefert das Thema, die Bildung geschieht im Unterricht.</p>
      <dl class="gl-stufen">
        <dt>Verhalten lenken</dt><dd>Der Unterricht vermittelt, was richtig ist, und zielt auf erwünschtes Verhalten, zum Beispiel Energie sparen oder Abfall trennen. Das ist bei gesichertem Wissen sinnvoll, wirkt aber schnell belehrend.</dd>
        <dt>Urteilsfähigkeit stärken</dt><dd>Der Unterricht befähigt, selbst zu prüfen, abzuwägen und zu entscheiden, auch wenn das Ergebnis anders ausfällt als erwartet. Guter Unterricht verbindet beides (Vare und Scott 2007).</dd>
      </dl>
      </div>
    </section>

    <section id="bne-dimensionen">
      <h2>Drei Dimensionen</h2>
      <div class="faq-a">
      <p>Die 17 Ziele für nachhaltige Entwicklung (SDGs) der Vereinten Nationen lassen sich den drei Dimensionen zuordnen. Diese Website folgt dem Modell des SDG-Wedding-Cakes (Stockholm Resilience Centre, Rockström und Sukhdev 2016): Die Dimensionen stehen nicht gleichrangig nebeneinander, sondern bauen aufeinander auf wie die Schichten einer Torte. Nach diesem Modell richten sich auch der Filter auf den Seiten der Berufe und Fächer und die Gliederung im Bericht „Nachhaltige Entwicklung im Lehrplan“.</p>
      </div>
      <div class="bne-bild">
        <figure class="bne-fig noprint">${torte()}<figcaption class="klein">Eine Schicht wählen, um ihre SDGs zu sehen. Eigene Darstellung nach dem SDG-Wedding-Cake.</figcaption></figure>
        <div class="bne-tafeln" aria-live="polite">${torteTexte()}</div>
      </div>
    </section>

    <section id="bne-gestaltungskompetenz">
      <h2>Gestaltungskompetenz nach de Haan</h2>
      <div class="faq-a">
      <p>Bildung für nachhaltige Entwicklung soll nicht nur Wissen vermitteln, sondern befähigen, nachhaltige Entwicklung mitzugestalten. Der Erziehungswissenschaftler Gerhard de Haan hat dafür den Begriff Gestaltungskompetenz geprägt. Er umfasst Wissen darüber, wie nachhaltige Entwicklung vorankommt und woran nicht nachhaltige Entwicklung zu erkennen ist, sowie die Werte und Fähigkeiten, die zu eigenem und gemeinsamem Handeln motivieren. Die Gestaltungskompetenz gliedert sich in zwölf Teilkompetenzen in drei Bereichen. Bezeichnungen und Bereiche folgen der BNE-Box der LMU München, dort stehen auch ausführliche Beschreibungen (${link(BNE_BOX, 'BNE-Kompetenzen')}).</p>
      </div>
      <div class="bne-bild">
        <figure class="bne-fig noprint">${blume()}<figcaption class="klein">Einen Bereich wählen, um seine Teilkompetenzen und die passenden Unterrichtsideen zu sehen. Eigene Darstellung.</figcaption></figure>
        <div class="bne-tafeln" aria-live="polite">${blumeTexte()}</div>
      </div>
      <div class="faq-a">
      <h3>Wie stark eine Teilkompetenz angesprochen wird</h3>
      <p>Jede ausgearbeitete Idee nennt höchstens zwei Teilkompetenzen, die im Ablauf am deutlichsten geübt werden, mit einer von drei Abstufungen:</p>
      <dl class="gl-stufen">
        <dt>thematisiert</dt><dd>Die Teilkompetenz ist Gegenstand des Gesprächs, wird aber nicht eigens geübt.</dd>
        <dt>gefördert</dt><dd>Eine konkrete Lernaktivität übt sie ein.</dd>
        <dt>gefördert und überprüfbar</dt><dd>Zusätzlich macht ein Lernprodukt oder die Aufgabenidee sie beobachtbar.</dd>
      </dl>
      <p>Eine Aufgabe zeigt nur, was sich in einer Antwort zeigt. „Überprüfbar“ gilt deshalb nur für Teilkompetenzen mit kognitivem Kern (1 bis 4, 8, 9, 12). Gemeinsam planen, an Entscheidungen teilhaben und selbstständig handeln (5, 6, 10) zeigen sich höchstens in einem Lernprodukt oder in der Beobachtung, andere motivieren sowie Empathie und Solidarität (7, 11) gelten höchstens als „gefördert“. Aus der Teilnahme an einer Aktivität wird kein gesicherter Kompetenzerwerb abgeleitet.</p>
      <p>Im handlungsorientierten Unterricht nach dem Lernfeldkonzept (Informieren, Planen, Entscheiden, Durchführen, Kontrollieren, Bewerten) bieten vor allem Planen, Entscheiden und Bewerten Gelegenheiten für die Gestaltungskompetenz.</p>
      </div>
    </section>

    <section id="bne-handabdruck">
      <h2>Fußabdruck und Handabdruck</h2>
      <div class="faq-a">
      <dl class="gl-stufen">
        <dt>Fußabdruck</dt><dd>Wie stark belastet das eigene Handeln Umwelt und Mitmenschen? Der Fußabdruck zeigt, wo Wirkung entsteht. Allein betrachtet führt er leicht zu Verzicht, schlechtem Gewissen und dem Gefühl, gegen große Probleme nichts ausrichten zu können.</dd>
        <dt>Handabdruck</dt><dd>Was bewirkt das eigene Handeln positiv, vor allem wenn es Bedingungen verändert, die das Handeln vieler prägen? Der Handabdruck baut auf der Analyse des Fußabdrucks auf und richtet den Blick auf Gestaltung (Germanwatch).</dd>
      </dl>
      <p>Auszubildende haben im Beruf einen Handabdruck, der über das Private hinausgeht: Sie wählen Betriebsmittel aus, beraten Kundschaft, bringen Verbesserungsvorschläge ein, wirken in der Jugend- und Auszubildendenvertretung mit und gestalten die eigene Schule. Eine gut begründete Empfehlung an eine Kundin kann mehr bewirken als viele kleine Verzichte.</p>
      <h3>Selbstwirksamkeit in den Unterrichtsideen</h3>
      <p>Selbstwirksamkeit entsteht, wenn Lernende erleben, dass ihr Handeln etwas bewirkt. Die Unterrichtsideen greifen das so auf:</p>
      <ul class="punkte">
        <li><b>Eigener Fall, wo es passt:</b> Klassenraum, Schulwerkstatt, Gemeinde oder, freiwillig, der Ausbildungsbetrieb. Ein vorbereiteter Musterfall steht immer zur Verfügung.</li>
        <li><b>Echter Adressat:</b> Das Ergebnis geht an jemanden, der darüber entscheidet, etwa Schulleitung, Hausmeister, Systembetreuung oder Gemeinde, oder die Klasse setzt selbst etwas um.</li>
        <li><b>Offenes Ergebnis:</b> Die Klasse entscheidet selbst, was sie empfiehlt. Auch „lohnt sich nicht“ ist eine gute, begründete Antwort (Beutelsbacher Konsens).</li>
        <li><b>Rückmeldung aufgreifen:</b> Die Antwort wird später besprochen, auch eine Ablehnung. Dann wird geklärt, wer entscheidet und warum.</li>
        <li><b>Betriebe als Partner:</b> Beispiele aus dem Betrieb sind freiwillig, Vorschläge an Ausbildende sind ein Angebot und kein Auftrag. Die Schule bewertet Betriebe nicht.</li>
        <li><b>Nur wo es Sinn ergibt:</b> Beim Prüfen von Schutzmaßnahmen oder beim Aufbau von Grundlagenwissen bleibt es bei einer klaren Leitfrage.</li>
      </ul>
      <p>Ideen mit einem solchen Schritt nennen unter „Wirkung (Handabdruck)“, an wen sich das Ergebnis richtet und was geschieht. Wie die Ideen sonst aufgebaut sind, steht unter <a href="#/grundlagen">Grundlagen</a>.</p>
      </div>
    </section>

    <details class="kasten" id="bne-quellen">
      <summary><span class="sum-t">Quellen</span></summary>
      <div class="faq-a"><ul class="gl-quellen">${QUELLEN.map((x) => `<li>${x}</li>`).join('')}</ul></div>
    </details>
  </div>`;
  main.querySelector('#drucken').addEventListener('click', () => druckeAnsicht(main));
  grafikVerbinden(main, 'wc', 'wc-oeko');
  grafikVerbinden(main, 'gk', 'gk-sach');
  ideenJeKompetenz(main).catch(() => {
    main.querySelectorAll('.bne-ideen').forEach((el) => (el.innerHTML = '<span class="klein">Die Ideen konnten nicht geladen werden.</span>'));
  });
}
