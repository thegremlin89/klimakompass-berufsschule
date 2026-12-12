// Grundlagen: worauf die ausgearbeiteten Unterrichtsideen beruhen (Nachhaltigkeit und BNE, Fußabdruck und Handabdruck,
// Gestaltungskompetenz, Unterrichtsqualität,
// Beutelsbacher Konsens, Sprechen über Nachhaltigkeit ohne Angst, typische Fehlvorstellungen) und Quellen.
// Inhalte und Quellen von Simon am 12.12.2026 freigegeben, Vorbild ist die Grundlagenseite des Klimakompasses Gymnasium.
import { verzeichnis, gemeinsam, beruf, fach } from './daten.js';
import { esc, druckeAnsicht } from './hilfen.js';
import { GK, GK_GRUPPEN, ausgearbeitet, ideeDatei } from './impuls.js';

const link = (url, text) => `<a href="${esc(url)}" rel="noopener">${esc(text)}</a>`;

const FEHL = [
  ['Nachhaltigkeit heißt Umweltschutz.',
    'Nachhaltige Entwicklung hat eine ökologische, eine soziale und eine ökonomische Dimension. Arbeitsschutz, menschenwürdige Arbeit, Mitbestimmung oder Wirtschaftlichkeit über die Nutzungsdauer gehören ebenso dazu wie Klima- und Ressourcenschutz. Der Filter nach Dimension auf jeder Berufsseite zeigt diese Breite.'],
  ['Effizientere Technik senkt den Energiebedarf automatisch.',
    'Effizienz senkt den Bedarf je Nutzung. Wird ein Gerät oder eine Anlage dadurch häufiger oder in größerem Umfang genutzt, kann ein Teil der Einsparung wieder verloren gehen (Rebound-Effekt). Deshalb lohnt die Betrachtung des gesamten Systems, zum Beispiel Laufzeiten, Teillast und Regelung.'],
  ['Nachhaltigkeit kostet den Betrieb nur Geld.',
    'Eine Betrachtung über die Nutzungsdauer (Lebenszykluskosten) zeigt oft, dass höhere Anschaffungskosten durch niedrigere Betriebskosten ausgeglichen werden. Es gibt aber auch echte Zielkonflikte. Sie werden im Unterricht offen benannt und nicht übergangen.'],
  ['Allein lässt sich ohnehin nichts bewirken.',
    'Fachkräfte treffen oder beeinflussen im Beruf Entscheidungen mit langer Wirkung: bei Auswahl, Planung, Installation, Wartung und in der Beratung von Kundinnen und Kunden. Persönliches Verhalten und betriebliche oder gesellschaftliche Entscheidungen gehören zusammen. Der Blick auf den Handabdruck macht diese Wirkung sichtbar.'],
  ['Wenn ein Gerät aus ist, nimmt es keine Leistung auf.',
    'Viele Geräte nehmen im Bereitschaftsbetrieb weiter Leistung auf. Erst die Trennung vom Netz beendet die Aufnahme. Die Idee „Leistungsaufnahme von Geräten messen“ (Jgst. 10, LF 1) macht das messbar.']
];

const QUELLEN = [
  ['Nachhaltigkeit, BNE und Handabdruck', [
    'Hauff, V. (Hrsg.) (1987): Unsere gemeinsame Zukunft. Der Brundtland-Bericht der Weltkommission für Umwelt und Entwicklung. Greven: Eggenkamp.',
    'Vare, P.; Scott, W. (2007): Learning for a Change. Exploring the Relationship Between Education and Sustainable Development. Journal of Education for Sustainable Development 1(2), 191 bis 198.',
    `Germanwatch e. V.: Was ist der Handabdruck? ${link('https://www.germanwatch.org/de/handabdruck', 'germanwatch.org/de/handabdruck')} (abgerufen am 12.12.2026). Germanwatch ist eine Nichtregierungsorganisation mit eigenen politischen Positionen.`
  ]],
  ['Gestaltungskompetenz', [
    `de Haan, G.: Die zwölf Teilkompetenzen der Gestaltungskompetenz. ${link('https://www.globaleslernen.de/sites/default/files/files/link-elements/die_zwoelf_kompetenzen_der_bne_de_haan.pdf', 'globaleslernen.de (PDF)')}.`,
    `LMU München: BNE-Box, BNE-Kompetenzen. ${link('https://www.bne-box.lehrerbildung-at-lmu.mzl.lmu.de/bne-kompetenzen/', 'bne-box.lehrerbildung-at-lmu.mzl.lmu.de')} (Bezeichnungen und Gruppen der Teilkompetenzen).`
  ]],
  ['Unterrichtsqualität', [
    'Klieme, E.; Schümer, G.; Knoll, S. (2001): Mathematikunterricht in der Sekundarstufe I: „Aufgabenkultur“ und Unterrichtsgestaltung. In: BMBF (Hrsg.): TIMSS. Impulse für Schule und Unterricht. Bonn, S. 43 bis 57 (Basisdimensionen der Unterrichtsqualität).',
    `Praetorius, A.-K. u. a. (2020): Unterrichtsqualität in den Fachdidaktiken im deutschsprachigen Raum. Zwischen Generik und Fachspezifik. Unterrichtswissenschaft 48, 409 bis 446. ${link('https://doi.org/10.1007/s42010-020-00082-8', 'doi:10.1007/s42010-020-00082-8')}.`,
    'Hattie, J. (2009): Visible Learning. A Synthesis of over 800 Meta-Analyses Relating to Achievement. London: Routledge.',
    `Zur methodischen Kritik: Bergeron, P.-J.; Rivard, L. (2017): How to engage in pseudoscience with real data. McGill Journal of Education 52(1). ${link('https://mje.mcgill.ca/article/view/9475', 'mje.mcgill.ca')}.`,
    `Boeve-de Pauw, J.; Gericke, N.; Olsson, D.; Berglund, T. (2015): The Effectiveness of Education for Sustainable Development. Sustainability 7(11), 15693 bis 15717. ${link('https://doi.org/10.3390/su71115693', 'doi:10.3390/su71115693')}.`,
    `Sass, W.; Boeve-de Pauw, J.; De Maeyer, S.; Van Petegem, P. (2023): Honing action competence in sustainable development: what happens in classrooms matters. Environment, Development and Sustainability 25, 3649 bis 3670. ${link('https://doi.org/10.1007/s10668-022-02195-9', 'doi:10.1007/s10668-022-02195-9')}.`
  ]],
  ['Fair unterrichten und Sprechen ohne Angst', [
    `Wehling, H.-G. (1977): Konsens à la Beutelsbach? In: Schiele, S.; Schneider, H. (Hrsg.): Das Konsensproblem in der politischen Bildung. Stuttgart: Klett. Erläuterung der Bundeszentrale für politische Bildung: ${link('https://www.bpb.de/die-bpb/ueber-uns/auftrag/51310/beutelsbacher-konsens/', 'bpb.de')}.`,
    `Hickman, C. u. a. (2021): Climate anxiety in children and young people and their beliefs about government responses to climate change: a global survey. The Lancet Planetary Health 5(12), e863 bis e873. ${link('https://doi.org/10.1016/S2542-5196(21)00278-3', 'doi:10.1016/S2542-5196(21)00278-3')}.`,
    'Ojala, M. (2012): Hope and climate change: the importance of hope for environmental engagement among young people. Environmental Education Research 18(5), 625 bis 642.'
  ]]
];

const pdf = (i) => `<a class="klein" href="${esc(ideeDatei(i.titel))}" download>PDF</a>`;

// Liste aller ausgearbeiteten Ideen (Berufe und allgemeinbildende Fächer) mit Link zur Fundstelle.
async function ideenListe() {
  const gruppen = [];
  const gesehen = new Set();
  const vz = await verzeichnis();
  for (const e of vz.berufe.filter((x) => x.datei)) {
    const d = await beruf(e.id);
    const zeilen = [];
    for (const lf of d?.beruf.lernfelder || [])
      for (const i of lf.ideen || [])
        // Ideen der gemeinsamen Jgst. 10 nur einmal (beim ersten Beruf des Berufsfelds).
        if (ausgearbeitet(i) && !gesehen.has(i.titel) && gesehen.add(i.titel)) zeilen.push(`<li><a href="#/beruf/${esc(e.id)}/lf/${lf.nr}">${esc(i.titel)}</a> <span class="klein">Jgst. ${esc(lf.jgst)}, LF ${lf.nr}${i.dauer ? `, ${esc(i.dauer)}` : ''}</span> ${pdf(i)}</li>`);
    if (zeilen.length) gruppen.push([d.beruf.name, zeilen]);
  }
  const g = await gemeinsam();
  for (const a of (g.allgemeinbildung || []).filter((x) => x.id && x.datei)) {
    const f = await fach(a.id);
    const zeilen = [];
    for (const m of f?.module || [])
      for (const i of m.ideen || [])
        if (ausgearbeitet(i)) zeilen.push(`<li><a href="#/fach/${esc(a.id)}/modul/${esc(m.nr)}">${esc(i.titel)}</a> <span class="klein">Modul ${esc(m.nr)}${i.dauer ? `, ${esc(i.dauer)}` : ''}</span> ${pdf(i)}</li>`);
    if (zeilen.length) gruppen.push([f.name, zeilen]);
  }
  return gruppen.length
    ? gruppen.map(([name, zeilen]) => `<h4>${esc(name)} <span class="klein">(${zeilen.length})</span></h4><ul class="gl-ideen">${zeilen.join('')}</ul>`).join('')
    : '<p>Noch keine.</p>';
}

export async function grundlagenAnsicht(main) {
  const gruppen = GK_GRUPPEN.map(([name, nrs]) => `<div class="gl-gruppe"><h3>${esc(name)}</h3><ol class="gl-gk">${nrs
    .map((n) => `<li><span class="im-gk-nr" aria-hidden="true">${n}</span><span>${esc(GK[n])}</span></li>`)
    .join('')}</ol></div>`).join('');
  main.innerHTML = `<div class="wrap faq grundlagen">
    <h1>Grundlagen</h1>
    <p class="lead">Worauf die ausgearbeiteten Unterrichtsideen beruhen und wie Themen nachhaltiger Entwicklung fachlich sicher und fair unterrichtet werden.</p>
    <p class="noprint"><button type="button" class="knopf" id="drucken">Seite drucken</button></p>
    <div class="faq-liste">

    <details class="kasten" id="gl-ideen">
      <summary><span class="sum-t">Ausgearbeitete Unterrichtsideen</span></summary>
      <div class="faq-a">
      <p>Zu jedem Bezug im Lehrplan gibt es mindestens eine Unterrichtsidee. Die Ideen sind als Stundenablauf ausgearbeitet und tragen das Etikett „mit Stundenablauf“. Sie enthalten Leitfrage, Lernziele, Erfolgskriterien in „Ich kann“-Form, einen Ablauf mit Zeiten und Sozialformen, einen Zwischencheck, Material, eine typische Fehlvorstellung, eine Aufgabenidee mit Erwartungshorizont und die geförderte Gestaltungskompetenz. Wo es passt, endet eine Idee mit einem Schritt, der über den Unterricht hinaus wirkt (Wirkung, Handabdruck).</p>
      <p>Die Ausarbeitungen gehen über den Lehrplan hinaus und bringen Fachwissen ein. Sie sind Vorschläge, die an die eigene Klasse angepasst werden. Zahlen wie Preise oder Emissionsfaktoren sind Beispielwerte und vor dem Einsatz zu prüfen. Die Zeit ist Teil des Zeitrichtwerts des Lernfelds und kommt nicht hinzu.</p>
      <h3>Bisher ausgearbeitet</h3>
      <div id="gl-ideen-liste"><p class="klein">Wird geladen.</p></div>
      </div>
    </details>

    <details class="kasten" id="gl-handabdruck">
      <summary><span class="sum-t">Nachhaltigkeit, BNE und Handabdruck</span></summary>
      <div class="faq-a">
      <p><b>Nachhaltigkeit</b> beschreibt ein Ziel: die Bedürfnisse der heutigen Generation decken, ohne die Möglichkeiten künftiger Generationen zu gefährden (Brundtland-Bericht 1987). Sie hat eine ökologische, eine soziale und eine ökonomische Dimension. Die Lehrplanbezüge auf dieser Seite zeigen, wo solche Themen im Plan stehen.</p>
      <p><b>Bildung für nachhaltige Entwicklung</b> beschreibt einen Bildungsprozess. Lernende übernehmen nicht ein vorgegebenes Verhalten, sondern verstehen Zusammenhänge, wägen Zielkonflikte ab und entscheiden und handeln begründet selbst. De Haan nennt das Gestaltungskompetenz. Das Wort Entwicklung zeigt: Das Ziel steht nicht ein für alle Mal fest, es wird immer wieder neu ausgehandelt. Der Lehrplan liefert das Thema, die Bildung geschieht im Unterricht.</p>
      <dl class="gl-stufen">
        <dt>Verhalten lenken</dt><dd>Der Unterricht vermittelt, was richtig ist, und zielt auf erwünschtes Verhalten, zum Beispiel Energie sparen oder Abfall trennen. Das ist bei gesichertem Wissen sinnvoll, wirkt aber schnell belehrend.</dd>
        <dt>Urteilsfähigkeit stärken</dt><dd>Der Unterricht befähigt, selbst zu prüfen, abzuwägen und zu entscheiden, auch wenn das Ergebnis anders ausfällt als erwartet. Guter Unterricht verbindet beides (Vare und Scott 2007).</dd>
      </dl>
      <h3>Fußabdruck und Handabdruck</h3>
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
      <p>Ideen mit einem solchen Schritt nennen unter „Wirkung (Handabdruck)“, an wen sich das Ergebnis richtet und was geschieht.</p>
      </div>
    </details>

    <details class="kasten" id="gl-gestaltungskompetenz">
      <summary><span class="sum-t">Gestaltungskompetenz nach de Haan</span></summary>
      <div class="faq-a">
      <p>Bildung für nachhaltige Entwicklung soll nicht nur Wissen vermitteln, sondern befähigen, nachhaltige Entwicklung mitzugestalten. Der Erziehungswissenschaftler Gerhard de Haan hat dafür den Begriff Gestaltungskompetenz geprägt. Er umfasst Wissen darüber, wie nachhaltige Entwicklung vorankommt und woran nicht nachhaltige Entwicklung zu erkennen ist, sowie die Werte und Fähigkeiten, die zu eigenem und gemeinsamem Handeln motivieren. Die Gestaltungskompetenz gliedert sich in zwölf Teilkompetenzen in drei Bereichen. Die Bezeichnungen folgen der BNE-Box der LMU München.</p>
      <div class="gl-gruppen">${gruppen}</div>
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
    </details>

    <details class="kasten" id="gl-unterricht">
      <summary><span class="sum-t">Guter Unterricht und BNE</span></summary>
      <div class="faq-a">
      <p>Methoden wie Planspiel, Projekt oder Zukunftswerkstatt sind zunächst die äußere Form des Unterrichts. Ob Lernende dabei etwas lernen, entscheidet sich an den Tiefenstrukturen. Die deutschsprachige Unterrichtsforschung fasst sie in drei Basisdimensionen der Unterrichtsqualität zusammen (Klieme u. a. 2001, Praetorius u. a. 2020).</p>
      <dl class="gl-stufen">
        <dt>Klassenführung</dt><dd>Klarer Ablauf, gut genutzte Lernzeit, eindeutige Arbeitsaufträge. In den Ideen: Phasen mit Zeiten und Sozialformen, vorbereitetes Material.</dd>
        <dt>Konstruktive Unterstützung</dt><dd>Rückmeldung während des Lernens, produktiver Umgang mit Fehlern, Hilfen an schwierigen Stellen. In den Ideen: Zwischencheck mit einer Reaktion, typische Fehlvorstellung mit fachlicher Klärung.</dd>
        <dt>Kognitive Aktivierung</dt><dd>Herausfordernde Fragen, Anknüpfen an Vorwissen, Vermutungen begründen und prüfen. In den Ideen: Leitfrage, Schätzung vor der Messung, Entscheidung an einem Fallbeispiel aus dem Betrieb.</dd>
      </dl>
      <h3>Sichtbares Lernen</h3>
      <p>John Hattie (2009) hat in einer Synthese vieler Metaanalysen herausgearbeitet, was Lernen besonders fördert. Für die Praxis hilfreich ist die Kernbotschaft: Lernziele und Erfolgskriterien sind für die Lernenden sichtbar, und Lehrkräfte wie Lernende erhalten laufend Rückmeldung über den Lernstand. Deshalb nennen die ausgearbeiteten Ideen Erfolgskriterien in „Ich kann“-Form und einen Zwischencheck. Hatties Ranglisten von Effektstärken sind methodisch umstritten (Bergeron und Rivard 2017) und nicht als genaue Messwerte zu lesen. Als Orientierung für die Planung sind die Grundsätze dennoch nützlich.</p>
      <h3>Was die Forschung zur Wirksamkeit von BNE sagt</h3>
      <p>Eine schwedische Studie mit über 2.400 Schülerinnen und Schülern zeigt, dass BNE das Nachhaltigkeitsbewusstsein von Lernenden beeinflussen kann (Boeve-de Pauw u. a. 2015). Neuere Studien betonen, dass es auf den Unterricht in der einzelnen Klasse ankommt (Sass u. a. 2023). BNE wirkt also nicht durch das Thema allein, sondern durch die Qualität des Unterrichts.</p>
      </div>
    </details>

    <details class="kasten" id="gl-fair">
      <summary><span class="sum-t">Fachlich sicher und fair unterrichten</span></summary>
      <div class="faq-a">
      <p>Für kontroverse Fragen gelten die Grundsätze des Beutelsbacher Konsenses (Wehling 1977):</p>
      <dl class="gl-stufen">
        <dt>Überwältigungsverbot</dt><dd>Lernende werden nicht im Sinne erwünschter Meinungen überrumpelt. Sie bilden sich ein eigenes Urteil.</dd>
        <dt>Kontroversitätsgebot</dt><dd>Was in Wissenschaft, Politik und Wirtschaft kontrovers ist, erscheint auch im Unterricht kontrovers.</dd>
        <dt>Orientierung an den Lernenden</dt><dd>Lernende werden befähigt, eine Situation und ihre eigenen Interessen zu analysieren und Einfluss zu nehmen.</dd>
      </dl>
      <h3>In der Praxis</h3>
      <ul class="punkte">
        <li>Rollen in Debatten und Planspielen zulosen statt wählen lassen und alle Seiten mit gleichwertigen Informationen ausstatten.</li>
        <li>Leistungen nach der Qualität der Begründung bewerten, nicht nach der vertretenen Position. Eine Änderung des eigenen Standpunkts ist ausdrücklich erlaubt.</li>
        <li>Gesicherte Befunde nicht zur Abstimmung stellen. Dass der Mensch das Klima erwärmt, wird nicht durch eine Gegenmeinung „ausbalanciert“. Kontrovers sind Bewertungen, Interessen und politische Maßnahmen.</li>
        <li>Wertungen als Wertungen kennzeichnen und Interessen offenlegen, ohne sie abzuwerten.</li>
      </ul>
      <h3>Besonderheiten der Berufsschule</h3>
      <p>Auszubildende stehen in einem Ausbildungsverhältnis. Ausbildungsbetrieb, Branche oder Beruf von Angehörigen werden im Unterricht nicht bloßgestellt, etwa in der Automobilindustrie, der Energiewirtschaft oder der Landwirtschaft. Beispiele aus dem eigenen Betrieb sind freiwillig und lassen sich anonymisieren. Fallbeispiele, die die Lehrkraft vorgibt, arbeiten mit erfundenen Betrieben. Sichtweisen von Betrieb, Beschäftigten, Kundschaft und Umwelt stehen gleichberechtigt nebeneinander, Zielkonflikte zwischen ihnen werden benannt.</p>
      </div>
    </details>

    <details class="kasten" id="gl-angst">
      <summary><span class="sum-t">Über Nachhaltigkeit sprechen, ohne Angst zu machen</span></summary>
      <div class="faq-a">
      <p>Viele junge Menschen machen sich große Sorgen um das Klima. In einer Befragung von 10.000 jungen Menschen zwischen 16 und 25 Jahren in zehn Ländern waren 59 Prozent sehr oder extrem besorgt, rund 45 Prozent gaben an, dass diese Gefühle ihren Alltag beeinträchtigen (Hickman u. a. 2021). Sorge ist eine verständliche Reaktion auf eine reale Bedrohung. Unterricht kann sie verstärken oder in Verständnis und Handlungsfähigkeit überführen.</p>
      <h3>Fünf Grundsätze</h3>
      <dl class="gl-stufen">
        <dt>Gefühle zulassen, nicht bewerten.</dt><dd>Ein kurzer Raum genügt, etwa eine offene Frage zu Beginn. Der Unterricht wird dadurch nicht zur Therapie, er nimmt die Lernenden ernst.</dd>
        <dt>Klar und unaufgeregt informieren.</dt><dd>Fakten sachlich darstellen, ohne Katastrophensprache und ohne Verharmlosung. Unsicherheiten benennen, Entwicklungen als Wenn-dann-Aussagen zeigen.</dd>
        <dt>Handlungsmöglichkeiten zeigen, vor allem berufliche und gemeinsame.</dt><dd>Selbstwirksamkeit entsteht, wenn Lernende erleben, dass ihr Handeln etwas bewirkt: am Arbeitsplatz, bei der Auswahl von Betriebsmitteln, in der Beratung von Kundschaft, in Schulprojekten. Die Verantwortung liegt nicht allein beim persönlichen Verhalten.</dd>
        <dt>Konstruktive Hoffnung stärken.</dt><dd>Hilfreich ist Hoffnung, die sich auf Wissen und eigenes Handeln stützt, nicht Verdrängung und nicht Schuldzuweisung (Ojala 2012). Dazu gehört, Erfolge zu zeigen, etwa technische Lösungen, die im eigenen Beruf umgesetzt werden.</dd>
        <dt>Fair bleiben.</dt><dd>Nach dem Beutelsbacher Konsens werden Lernende nicht überwältigt, und niemand wird für den eigenen Betrieb, die Branche oder private Entscheidungen bloßgestellt.</dd>
      </dl>
      <p><b>Wenn es jemandem nicht gut geht:</b> aufmerksam bleiben, ein Gespräch unter vier Augen anbieten und bei anhaltender Belastung Beratungslehrkraft, Schulpsychologie oder, wo vorhanden, Schulsozialarbeit einbeziehen. Unterstützung bieten auch die Staatlichen Schulberatungsstellen in Bayern.</p>
      </div>
    </details>

    <details class="kasten" id="gl-fehlvorstellungen">
      <summary><span class="sum-t">Häufige Fehlvorstellungen</span></summary>
      <div class="faq-a">
      <p>Fehlvorstellungen sind oft gut begründete Alltagserfahrungen. Sie lassen sich nicht einfach durch die richtige Antwort ersetzen, sondern werden im Unterricht aufgegriffen, geprüft und geklärt. Die ausgearbeiteten Ideen nennen jeweils die Fehlvorstellungen, die zu ihrem Thema passen. Übergreifend begegnen häufig:</p>
      <dl class="im-fehl">${FEHL.map(([v, k]) => `<dt>„${esc(v)}“</dt><dd>${esc(k)}</dd>`).join('')}</dl>
      </div>
    </details>

    <details class="kasten" id="gl-quellen">
      <summary><span class="sum-t">Quellen</span></summary>
      <div class="faq-a">
      ${QUELLEN.map(([t, xs]) => `<h3>${esc(t)}</h3><ul class="gl-quellen">${xs.map((x) => `<li>${x}</li>`).join('')}</ul>`).join('')}
      <p class="klein">Grundlage der Lehrplanbezüge sind ausschließlich die Lehrpläne, Rahmenlehrpläne und Ausbildungsordnungen, die bei jedem Beruf unter „Quellen“ stehen.</p>
      </div>
    </details>
    </div>
  </div>`;
  main.querySelector('#drucken').addEventListener('click', () => druckeAnsicht(main));
  // Liste nachladen, ohne das Springen zu einem Abschnitt zu verzögern.
  const ziel = main.querySelector('#gl-ideen-liste');
  ideenListe()
    .then((h) => {
      ziel.innerHTML = h;
      // Die Liste steht oben. Nach dem Laden den angesprungenen Abschnitt erneut ausrichten.
      const k = location.hash.split('/')[2];
      if (k && k !== 'ideen') document.getElementById(`gl-${k}`)?.scrollIntoView({ block: 'start' });
    })
    .catch(() => { ziel.innerHTML = '<p class="klein">Die Liste konnte nicht geladen werden.</p>'; });
}
