# secure-galvano-ai Homepage

**Status:** Live auf https://secure-galvano-ai.com
**HTTPS:** Aktiv (GitHub Pages + Let's Encrypt)
**Hosting:** GitHub Pages (kostenlos)
**Stand:** 2026-12-17

---

## Interne Doku

**Dieses Repo ist öffentlich.** Hier steht nur, was jeder lesen darf: Seiten, Erzeuger,
Prüfskripte, diese README und `AENDERUNGSPROZESS.md`. Alles Interne — Domains, DNS, Konten und
Dienste (`infrastruktur.md`), der monatliche Messlauf mit Kennzahlen (`OPTIMIERUNG.md`) und die
abgeschlossenen Herleitungen (`README-herleitung.md`) — liegt seit 17.12.2026 im privaten Repo
unter `BD/areas/homepage/`. **Nichts davon hierher zurück**, auch nicht als Zitat, Pfad oder Zahl.

## Stand der Website

Grundausstattung steht seit Mai 2026 (eigene Domain mit HTTPS, Impressum/Datenschutz, Bookings,
Open Graph, Sitemap, Search Console, JSON-LD, self-hosted Fonts, Clarity mit Opt-in-Consent).
Änderungsverlauf im `git log`, Wirkung im Monatsbericht (`OPTIMIERUNG.md` (interne Doku) §4).

**Offen in der Wirkungsmessung (November-Lauf):**
- **`#belege` direkt unter dem Hero, vor dem Pitch-Video** *(Stefan, 28.09.2026)*. Anlass: Clarity
  August 111 Sitzungen, 0 CTA-Klicks, Startseite mobil nur zu 5 % bis zum Ende gelesen
  (`BD/archive/akquise-strategie-h2-2026-in-areas-2026-10/benchmark-werchota.md` §4 Nr. 4).
  Ablesen: CTA-Klicks, mobile Scrolltiefe.
- **`#bestand` „Ihre Anlage muss nicht neu sein"** *(Stefan, 02.10.2026)* samt Gegenstück auf
  `leistungen.html` — Kennzahl in `OPTIMIERUNG.md` §4.
- **Für den Optimierungslauf nach dem Messpunkt 01.12.2026 vorgemerkt** *(Befund 21.10.2026; bis
  dahin zurückgestellt, damit der Versuch vom 03.11. zuordenbar bleibt)*: Startseite von zehn auf
  rund sechs Abschnitte (Kandidaten: Pitch-Video, „Aktuell" mit Rückblick vom 29.09., „So
  funktioniert's"; „Partner" bleibt wegen der gegenseitigen Verlinkung) und „Sicherheit" statt
  „Forschung" im Hauptmenü — nur mit Clarity-Beleg, höchstens drei Änderungen.
- **Versuch „Angebote und Hauptaufruf“ seit 03.11.2026** *(Clarity-Befund 28 Tage, Stefan: mehr Klicks
  und Ersttermine)*: zwei Startkarten mit sichtbarem Buchungsknopf, je Angebot nur der Beispiel-Befund,
  zwei Wege darunter; derselbe Hauptaufruf oben und unten auf Leistungen, Über mich, Demo; mobiler
  Sticky-CTA auf allen Inhaltsseiten außer `sicherheit.html`. Messpunkt 01.12.2026, `OPTIMIERUNG.md` §4.

### Regeln, die dauerhaft gelten

- **Förderlogos erst mit dem Förderungsvertrag** *(Stefan, 25.09.2026)*. Ein Logo in der
  Trust-Bar liest sich als „gefördert durch", egal was daneben steht. Solange ein Ansuchen in
  Begutachtung ist, steht es nur als Text auf `forschung.html` mit ehrlichem Status — dort ist
  das FFG-Kleinprojekt „ML Galvanik" bewusst **ohne Verfahren** (was gemacht wird, nicht wie) und
  ohne Datengeber beschrieben. Offen: FFG-Logo, Wiedervorlage in
  `BD/projects/ffg-kleinprojekt-2026/README.md` § *Termine*.
- **Partner stehen im Streifen „Partner" am Fuß der Startseite — nicht im Thema und nicht in
  der Trust-Bar** *(Stefan, 21.10.2026)*. Anlass: Ein Block „In Zusammenarbeit mit" direkt hinter
  dem eigenen Lernwerkzeug auf der damaligen Datenwerkstatt-Seite las sich für den Partner wie eine Mitarbeit an
  unserem Projekt. Der Streifen `#partner` (DE `index.html`, EN `en/index.html`, zwischen FAQ und
  Abschluss) trennt beides: **eigenes Wort „Partner" gegen „Gefördert durch", eigener Platz,
  eigene Optik** — flaches Logo im weißen Feld, ein Satz je Partner, alphabetisch, kein Beleg-Kontext.
  - **Jeder Satz sagt, dass der Partner eigenständig ist** („eigenständig betrieben", „run
    independently"). Keine Personennamen: Wer dort als Mensch steht, wirkt wie Personal.
  - **Logo nur vom Partner selbst oder von seinem eigenen Auftritt**, verkleinert und ohne
    Metadaten nach `assets/img/kooperation/`; Feld 160×60 px. `flex-shrink` gehört an den Link,
    nicht ans Bild — sonst quetscht der Textabsatz das Logo (21.10.2026: 58 statt 160 px).
  - **Das Feld ist für jeden Partner gleich groß, das Logo darin behält sein Seitenverhältnis**
    (`object-fit: contain`). Zwei Wortmarken haben selten dasselbe Format — eine feste Höhe am
    Bild zerrt die flachere in die Höhe (22.10.2026: 4:1 wäre auf 8:3 gezogen worden). Datei
    480 px breit, als Palettenbild (Herleitung: `README-herleitung.md` (interne Doku)).
  - Keine Partner-Begründung in Kommentaren oder Commits (Repo ist öffentlich).
- **Presse (`#aktuell`): maximal zwei Karten, veraltete ersetzen statt stapeln.** Eine sichtbar
  veraltete News-Sektion schadet mehr als keine. Eine Termin-Karte wird nach dem Termin getauscht
  (KI Days: seit 06.10.2026 Rückblick statt Ankündigung).
- **Keine Team-Sektion, keine Rollen-Kacheln, kein „wir".** Die Firmierung ist ein
  Einzelunternehmen — eine dargestellte Unternehmensstruktur wäre eine Irreführung über die
  Identität des Vertragspartners (Linie OLG München 6 U 1888/13 zur vorgetäuschten größeren
  Struktur). Fotos mit weiteren Personen sind trotzdem erlaubt, wenn sie einen **Anlass**
  dokumentieren statt eine Struktur: datierte Bildunterschrift, echter Termin, Freigabe der
  Abgebildeten. Vorbild ist das aws-Jurytermin-Foto auf `forschung.html` (17.08.2026).
  Die Kundensorge dahinter — „was, wenn der ausfällt?" — beantwortet kein Teamfoto, sondern ein
  benannter Mechanismus (Haftpflicht, Doku beim Kunden, Software läuft ohne ihn; § *Optional*).
- **„Lokale Datenverarbeitung", nicht „Ihre Daten bleiben bei Ihnen"** *(Stefan, 02.09.2026)* —
  der Wortlaut ist seitenübergreifend identisch: Startseiten-H2, Vertrauenszeile auf `demo.html`,
  Baustein *Laufende Überwachung* auf `leistungen.html`. Das Beleg-Foto in
  `#lokale-datenverarbeitung` (Entwicklungsrechner, Abgrenzung *Entwicklungsumgebung ≠ Hosting*)
  hat sein Gegenstück auf `leistungen.html` § *Was passiert mit unseren Daten?* — dort sichtbarer
  Text **und** FAQ-Schema gemeinsam ändern. Begriff nach außen: „Auswertung lokal, keine
  KI-Cloud, Übergabe verschlüsselt" (statt „kein Cloud-Upload", 03.09.2026).
- **Neue Seite? Den `preload`-Block für die Schriften mitkopieren.** Ohne ihn starten die
  Schriften erst, nachdem `fonts.css` geparst ist; der `font-display:swap`-Wechsel von Arial
  auf Montserrat/Open Sans verschiebt dann den Seitenkopf. Auf der Startseite waren das
  **CLS 0,153** bei einer Google-Grenze von 0,1 (gemessen 24.08.2026). Das `crossorigin` am
  Preload-Link ist Pflicht, auch bei eigener Domain — fehlt es, lädt der Browser jede Schrift
  zweimal. Prüfen mit `check_site.py` und im Netzwerk-Protokoll: jede `woff2` genau einmal.
- **Urheberrecht:** nur Kurzzitate mit Quellenangabe. **Keine VN-Fotos, kein VOL.AT-Logo als Bild**,
  kein selbst gehosteter Volltext — Nachdruckrechte liegen bei Russmedia/VN. Der VOL.AT-Artikel
  steht hinter einer Bezahlschranke, deshalb verlinken wir die WISTO-Fassung. Kaeme eine
  Verlagsfreigabe, ersetzt sie diesen Link — nicht stapeln.
- **Angebote seit 03.11.2026: zwei Startangebote, zwei Wege** *(Stefan; kanonisch
  `BD/areas/kundenprozess.md` § Zwei Pfade)*: Erstgespräch (kostenlos) → Standortanalyse **oder**
  Erstanalyse (je 1.500 €, nur diese beiden prominent als Karte). Danach **Weg A · Fehlerbild**:
  **Fehlerursachenanalyse mit Demo-Werkzeug** (nach Aufwand je Fehlerbild seit 17.12.2026,
  Stefan OP-71/OP-75, davor 5.000 €; Stundensatz nie auf der Seite; nach positiver Standort- oder
  Erstanalyse; Anker `#analyse-je-fehlerbild`, dort auch `#datenanalyse`, `#danach`) → **Einführung in den Betrieb**
  (nach Aufwand; `#einfuehrung`, `#ki-setup-check`, `#betreuung`), Betreuung je Anlage nur als
  Halbsatz. Oder **Weg B · KI-Anwendungsfall mit Ihrer eigenen KI** (nur nach der Standortanalyse):
  **KI-Fahrplan** (nach Aufwand seit 17.12.2026, davor 5.000 €; bis zu drei Anwendungsfälle: Machbarkeit, Kosten-Nutzen-Einschätzung,
  Fahrplan; `#ki-fahrplan`) → Arbeitsabläufe aufbauen und Mitarbeitende schulen (nach Aufwand).
  **Nicht mehr beworben:** die Begleitung der Fehlerbehebung (Absatz „Und danach?" und Abschnitt
  `#danach` entfallen), Training als eigenes Angebot. EN: *Path A – Defect pattern*, *Path B – AI
  use case with your own AI*, *AI Roadmap*, *Build workflows and train your team*. **Grundvoraussetzung** (gleicher Tag): Messwerte in einem
  Datenbanksystem, nicht in Excel-Tabellen; fehlt das, begleiten wir die Partnerwahl und den
  Aufbau der Aufzeichnung (nach Aufwand) — steht in beiden FAQ, bei Standort- und Erstanalyse und
  in `#bestand`. Abgelöste Angebote: `README-herleitung.md` (interne Doku). `ausbildung.html` (Datenwerkstatt) leitet
  seit 17.12.2026 auf `leistungen.html` weiter; die PDFs `ki-setup-check-*` liegen unverlinkt
  in `docs/`, das Datenwerkstatt-PDF ist seit 17.12.2026 entfernt (Stefan).
- ⛔ **Gesperrter Fachbegriff „Regelkarte"** *(Stefan, 11.09.2026)*: zu nah an einem Begriff eines
  Betriebs, fuer den Stefan gearbeitet hat — **auf keinem Kanal, auf dem Fremde mitlesen** (Website
  samt `alt`, `title`, Meta, HTML-Kommentar; LinkedIn, Flyer, Folie, Video). Statt dessen „Verlaufskurve",
  „die Kurve mit den Grenzen". Gegenprobe `grep -rn "Regelkarte" *.html` leer; `check_englisch.py`
  schlaegt auf `en/` an. Nicht betroffen: Demo `Badbuch.html` und BD-Projektdoku (nicht oeffentlich).
- **Gebaut werden Werkzeuge, nicht Auswertungen** *(Stefan, 13.09.2026)*: die Auswertung ist das
  Ergebnis, das Werkzeug der Gegenstand; „Auswertung" als Taetigkeit („bevor die erste Auswertung
  laeuft") bleibt richtig. Gilt auch fuer LinkedIn und Flyer.
- **Tracking-Konvention:** je CTA-Position ein eigener Event-Name (`cta-nav`, `cta-hero`,
  `cta-ablauf`, `cta-abschluss`, `cta-sticky`, `cta-whatsapp-fab`, `mail-abschluss`), Downloads als
  `pdf-<dateiname>`. **Keine generischen Selektoren** — die haben die Zahlen einmal verdoppelt
  (erster Optimierungslauf 10.08.2026: jeder CTA war doppelt verdrahtet).
- **Die Website ist eine Ausgabe, kein Master** *(Stefan, 17.12.2026, OP-72; ersetzt „bei Abweichung
  gilt die Website" vom 17.08.2026)*: Beträge `BD/areas/preise.yaml`, Stufen `BD/areas/kundenprozess.md`,
  Wortlaut `BD/areas/brand/messaging.md`, Begründung `BD/areas/business-model.md` — volle Regel dort im
  Kopf (*Vorrangregel*). Weicht eine Seite ab, wird die Seite nachgezogen. Preise ausgeben mit
  `py "Business Development/scripts/preise.py"`; der Stundensatz steht nie auf der Website
  (`check_konsistenz.py` meldet ihn).
- **Anschrift, Buchungslink, Telefon, UID und Gruendungsdatum kommen aus `BD/areas/stammdaten.yaml`**
  *(seit 24.09.2026)*. Die Seiten sind statisches HTML und lesen die Datei nicht selbst —
  `py "Business Development/scripts/check_konsistenz.py"` meldet jede Seite, die eine abgeloeste
  Fassung traegt (alte Anschrift, Sammel-Buchungsseite, falsches Gruendungsdatum).
- **Beim Umbenennen oder Nachziehen einer Zahl `grep` über *alle* Seiten laufen lassen, nicht nur
  über die, die man gerade umbaut** — inklusive `<meta>`-Beschreibungen, `og:`-Tags und `en/`.
  Anlass: Nach der Umbenennung der Stufe „Diagnose" (31.08.2026) stand das alte Wort bis 03.09.
  noch viermal auf `sicherheit.html` und `ueber-mich.html`; die seit 15.09.2026 abgelöste
  Oberkante 130.000 € beim Einsparpotenzial (`BD/areas/preise.yaml` § `abgeloest`) bis 15.10. auf vier Seiten.
  Abgelöste Beträge und Spannen meldet `check_konsistenz.py` seit 17.12.2026 auch in Markdown-Doku,
  nicht aber im HTML — dort bleibt der `grep`.
- **Bewusst getragener Widerspruch, nicht erneut melden** *(Stefan, 11.08.2026)*:
  `docs/portrait_galvano_forum_2026.pdf` sagt „Trusted-AI-**Zertifizierung**" — weicht von der
  Linie ab (korrekt: *Modellpruefung*). Das Heft ist gedruckt; beim naechsten Nachdruck
  mitkorrigieren. Der Kontaktblock darin ist seit 25.09.2026 direkt im PDF getauscht
  (Original: `README-herleitung.md` (interne Doku)).

## Optional (noch offen)

- [ ] **Vier Zeilen „Ausfallsicherheit" bei `#ablauf`** (empfohlen statt Team-Sektion, § *Regeln, die dauerhaft gelten*).
- [ ] **UTM auf die eingehenden Links** setzen (Mailstufe 3, LinkedIn, Signatur) — die interne
      Verlinkung bleibt bewusst ohne UTM, sonst zerlegt sie die Sitzung. § *Demo-Seite*.

---

## Architektur (Single-Source, seit 2026-07-03)

Gemeinsame Bausteine liegen **an genau einer Stelle** und werden nicht mehr pro
Seite dupliziert. Wer Farben, Nav oder Footer aendert, editiert **eine** Quelle:

| Baustein | Single Source | Wird genutzt von |
|----------|---------------|------------------|
| Design-Tokens (Farben) + Reset + Typo + Container + Nav + Buttons (`.btn-primary`, `.btn-hell` auf hellem Grund) + section-header + Footer + WA-FAB + Sticky-CTA + fade-up + Sprachhinweis | `assets/css/base.css` | jede Seite (erstes CSS im `<head>`; seit 17.12.2026 auch `leistungen.html` und `sicherheit.html`) |
| **Seitenabschluss** `.abschluss` (Frage als H2, ein Satz, Knopf „Kostenloses Erstgespräch buchen“, höchstens ein Zweitknopf `.btn-hell`, Kleinzeile `.abschluss-klein`) | `assets/css/base.css` | jede Inhaltsseite DE + EN, seit 17.12.2026 (vorher sechs Bauarten, hell und dunkel gemischt). Neue Seite: diesen Baustein nehmen, keinen eigenen |
| Geteiltes Verhalten (Nav-Scroll, Mobile-Menue, fade-up, Sprachhinweis) | `assets/js/site.js` | jede Inhaltsseite (`defer`), seit 17.12.2026 auch `sicherheit.html` und `en/security.html` (vorher eigenes Menü-Skript) |
| Erklaervideo-Overlay und Vorschau (`.ev`) | `assets/js/erklaervideo.js` + `base.css` | `index.html`, `leistungen.html` (§ *Demo-Seite*, Ausnahme Angebotsvideos) |
| Nav + Footer + WA-FAB + Sticky (HTML), `hreflang`, CSS der englischen Seiten | `_generate_layout.py` -> Marker `<!-- BEGIN/END nav -->` usw. | alle Seiten in `PAGES` und `PAIRS` |

Die Markenfarben in `base.css :root` sind **kanonisch abgeleitet** aus
`Business Development/areas/brand/corporate_design.md`. Aendern sich Markenfarben, wird NUR
`base.css` editiert. Ad-hoc-Hex im Seiten-CSS vermeiden — stattdessen Token `var(--name)`.
Seiten-spezifisches CSS (Hero, einzelne Sektionen) bleibt im `<style>`-Block der Seite. Schriften
Montserrat (Headlines), Open Sans (Body), **self-hosted** (§ *Projektstruktur*, `fonts/`).

**Seit 17.12.2026 laden auch `leistungen.html` und `sicherheit.html` die `base.css`**; ihre Kopien von
Tokens, Reset, Nav, Fuss, WA-FAB, Sticky-CTA und `.ev` sind entfernt (Pixelvergleich alt/neu: Unterschiede
nur in Nav, Fuss und Abschnittsmarken, die seither wie auf den uebrigen Seiten aussehen). Ihr Seiten-CSS
behaelt nur, was es allein gibt; eigene Inhaltsbreite (1040 px), Knoepfe und Grundschrift sind seit demselben Tag weg.

**Eine Seite (wieder) aufnehmen:** Nav-Eintrag in `NAV_LINKS`, Seite in `PAGES`
(`_generate_layout.py`), Marker in die Seite setzen, Sitemap-Eintrag, Meta-Block samt `preload`
der Schriften — dann `py _generate_layout.py`, `check_site.py` **und** `check_inhalt.py`. Der
zweite faengt zu lange Titel und Beschreibungen und fehlende Sitemap-Eintraege ab; beim Aufbau von
der Datenwerkstatt-Seite am 02.09.2026 sind alle drei tatsaechlich aufgetreten.

**Nach einem groesseren Umbau: Klicktest gegen die Live-Seite** *(seit 21.10.2026)*:
`py -X utf8 _scripts/check_live.py` — jede Seite aus `sitemap.xml` am Bildschirm und am Handy,
jeder Link und Sprunganker, jede Kachel und Frage aufklappen, Videos, Konsolenfehler, seitliches
Verrutschen; dazu die Kennzahl „Angebote nach n Bildschirmen" am Handy. Bookings (417) und
LinkedIn (999) sperren automatische Abrufe und gelten nicht als Befund — die Buchungsseite nach
einer Aenderung von Hand oeffnen.

## Englische Fassung (`en/`) — seit 12.10.2026

**Zweck:** US-Besucher (und alle ohne Deutsch) mit demselben Argument erreichen *(Stefan,
12.10.2026)*. Übersetzt sind die Seiten, die einen Erstkontakt tragen, dazu die Haltungsseite
`ethik` (gilt für jeden Markt gleich); die Liste der Paare steht **genau einmal**, in `PAIRS` in
`_generate_layout.py`. Demo, Datenwerkstatt und Forschung bleiben deutsch — Videos und Unterlagen
dort sind deutsch. Impressum und Datenschutz bleiben deutsch und sind aus dem englischen Fuß mit
„(German)“ verlinkt; deutsche PDFs und Videos tragen dort „(PDF, German)“ bzw. „Video in German.“

**Was automatisch passiert** (`py _generate_layout.py`): englische Nav und Fuß, der
DE/EN-Schalter (`lang-en`/`lang-de`), die `hreflang`-Paare im Kopf beider Seiten (x-default =
Deutsch) und das **CSS**: Der erste `<style>`-Block der deutschen Seite wird 1:1 in den
Marker `styles` der englischen kopiert. **Layout-Änderungen auf der deutschen Seite wandern
damit ohne Zutun mit** — den Generator laufen lassen genügt.

**Was nicht automatisch passiert, ist der Text — dafür gibt es die Prüfung.**
`_scripts/check_englisch.py` hält unter `en/_quelle/` fest, auf welchem deutschen Stand jede
Übersetzung beruht (Kopf-Metadaten, JSON-LD und Seiteninhalt ohne generierte Blöcke). Weicht
die deutsche Seite ab, meldet sie die geänderten Zeilen als Diff. Sie läuft an drei Stellen:

1. in `check_site.py` (Gate 1 vor jedem Deploy, Exit 1),
2. als **pre-commit** dieses Repos (`py _scripts/check_englisch.py --hook-installieren`; der
   Hook liegt nicht im Repo, nach einem neuen Klon einmal ausführen),
3. täglich im Code-Wächter (`Englisch  homepage`).

**Regel: Wer eine deutsche Seite mit englischem Gegenstück ändert, zieht die englische im selben
Commit nach** — die gemeldeten Zeilen übersetzen, dann
`py _scripts/check_englisch.py --bestaetigen <deutsche-seite>.html`. Bestätigen ohne
Nachziehen hebelt die Kontrolle aus. Zusätzlich vergleicht die Prüfung Abschnitte,
Überschriften und Funnel-Marker beider Seiten — ein beim Nachziehen verlorener Abschnitt fällt
auch ohne Diff auf. **Grenze:** Sie sieht, *dass* sich das Deutsche geändert hat, nicht, ob die
Übersetzung gut ist.

**Konventionen für englische Seiten:**
- Gleiche `id`s und Klassen wie die deutsche Seite (CSS und Anker hängen daran); Verweise auf
  gemeinsame Dateien mit `../`.
- **Jeder Funnel-Marker endet auf `-en`**, `data-video` ebenso — sonst mischt Clarity beide
  Sprachen (`OPTIMIERUNG.md` §4).
- Glossar: Modellprüfung = *model audit* (nie *certification/certified*), Standortanalyse =
  *Site Assessment*, Erstanalyse = *Initial Data Check*, Fehlerursachenanalyse mit Demo-Werkzeug =
  *Root Cause Analysis with Demo Tool*, Einführung in den Betrieb = *Rollout into Operations*,
  KI-Fahrplan = *AI Roadmap*, Weg A/B = *Path A/B*,
  nach Aufwand = *billed by effort*, Erstgespräch = *intro call*, Lohngalvanik = *job shop*,
  Ausschuss = *scrap*, Reklamation = *customer complaint*. Abgelöst (03.11.2026): *Defect Analysis*,
  *AI Base Setup*, *Data Workshop*.
  „Regelkarte“ ist auch als *control chart* gesperrt (die Prüfung schlägt an).
- Was nur für Österreich gilt (Förderprogramme), entfällt auf Englisch. Preise als
  „€1,500 net (excl. VAT)“.
- Englische FAQ-Knoten im JSON-LD tragen eigene `@id`s unter `/en/`.
- Die Unternehmenspräsentation gibt es auf Englisch als eigenes PDF (`company-presentation_…`),
  nicht das deutsche.

**Der Hinweis für Browser ohne Deutsch** (`site.js`): fest positioniert, einmal je Sitzung,
nur auf deutschen Seiten, die den Sprachschalter tragen. **Bewusst keine automatische
Umleitung** — Google rät davon ab, der Crawler käme sonst nicht mehr an die deutschen Seiten.
Das Skript bringt seinen Stil selbst mit. Seit 17.12.2026 lädt auch `sicherheit.html` `site.js`; ihr
eigenes Menü-Skript ist dafür entfernt (beide zusammen schalteten das Menü doppelt, gemessen 12.10.2026;
Menü am Handy nach dem Umbau geprüft).

## Demo-Seite (`demo.html`)

**Zwei Demo-Bereiche, gleich gebaut** *(Stefan, 15.12.2026)*: Reiter **„Machine Learning"**
(`demo.html`, vorher „Demo") und **„Agentic AI"** (`agentic-ai.html`). Beide folgen derselben
Reihenfolge: Kopf `.demo-hero` (Bereichsname als Label, H1, Vorspann, ein Knopf „Kostenloses
Erstgespräch buchen") → Video `.demo-video` mit `.demo-buehne` und Infozeile → „Was Sie im Video
sehen" (`.demo-punkte`, drei Punkte) → Rest der Seite. Die Bausteine stehen seit diesem Tag in
`base.css`, nicht mehr im Style-Block von `demo.html` - eine Aenderung wirkt auf beide. **Die
Adresse bleibt `demo.html`**: auf sie zeigen Mails, LinkedIn und die YouTube-Beschreibung; der
neue Name steht in Nav, Fuss, Label, `<title>` und `og:title`. Mit dem laengeren Reiternamen
braucht die Nav-Leiste bei 1248 px Fensterbreite 1122 von 1168 px - ein weiterer Reiter oder ein
laengerer Name verlangt eine hoehere Hamburger-Grenze (`base.css`, *Sechs Nav-Eintraege*).

**Zweck:** die einzige Landingpage der Seite im engeren Sinn — ein Zweck, ein Handlungsaufruf,
keine Ablenkung. Sie traegt das Demo-Video der Anwendung und ist das Ziel, auf das Mail, Telefon
und LinkedIn zeigen. Begruendung der Platzierung im ganzen Trichter: SharePoint
`…/06_Praesentationsmaterialien/Videos & Podcasts/20260901_Demo Video Hompage/00_LIESMICH_Platzierung-und-Funnelbefund.md`.

**Was drauf ist:** YouTube-ID **`RStpqzz3r5g`** („Prozessdaten auswerten — die Anwendung im
Ueberblick"), **4:51**, Stefans eigene Stimme. **Bleibt, wie es ist** *(Stefan, 17.12.2026)*: die am
09.09.2026 geplante Neuvertonung (vier Tonstellen, „technisch ausgereift" bei 4:14) ist verworfen.
Nicht gelistet, eingebunden ueber `youtube-nocookie.com` — kein Cookie vor
Klick, die Datenschutzerklaerung setzt das voraus. Die Seite ist indexiert und steht in der
`sitemap.xml`; zwei Verweise zeigen darauf: Startseite unter dem Pitch-Video
(`link-demo-startseite`) und `leistungen.html` in der Sektion *Fehlerursachenanalyse mit Demo-Werkzeug*
(`cta-demo-vorprojekt` — Ereignisname bewusst alt, sonst bricht die Clarity-Reihe).
**Nicht** in die Belegspalte bei `#standortanalyse` — die sammelt Belege zur *Standortanalyse*,
das Video zeigt die *Anwendung*; ein dort am 02.09.2026 gesetzter dritter Verweis konkurrierte
mit den anderen, statt zu fuehren. Als weitere Aufnahme steht nur „Auswertungen und
Berichte" *(Stefan, 09.09.2026)*, seit 17.12.2026 als Zeile unter den drei Punkten zusammen mit dem
Einseiter (`.demo-weiter`) statt als eigene Sektion; weitere Videos (`lWJQq0x2_1c`) gehen gezielt im Gespräch raus.
**Abschluss wie auf `agentic-ai.html`** (`.abschluss`): Frage „Soll so ein Werkzeug für Ihr Fehlerbild
entstehen?“, ein Satz mit dem Nebenweg `link-fehlerbild-demo`, ein Knopf. **Gegenstück:** Weg A auf
`leistungen.html` zeigt auf `demo.html`, Weg B auf `agentic-ai.html` (`link-agentic-leistungen`, Startseite
`link-agentic-startseite`).

**Die Seite erzaehlt DIE ANWENDUNG, nicht den Vor-Ort-Tag** *(Stefan, 02.09.2026; Anlass: kurzzeitig
stand hier die Standortanalyse-Fassung, das Video zeigt aber die Auswertung)*.
**Dauerregel daraus: Seite und Video muessen dasselbe versprechen.** Wird das Video getauscht,
wandern Ueberschrift, Vorspann, die drei Punkte *„Was Sie im Video sehen"*, `<title>`, die
`og:`-Tags und die Laengenangabe **im selben Zug** mit. Die Laenge steht an vier Stellen:
Infozeile unter dem Video (bis 15.12.2026 das Hero-Label), Meta-Description und je einmal im
Verweis auf Startseite und `leistungen.html`.

**Ein anderes Video einsetzen:** nur die ID im `<iframe>` tauschen, nie `youtube.com` statt
`youtube-nocookie.com`. **Kein zweites Video auf diese Seite.** Danach `check_site.py`, pushen,
Deploy bestaetigen (§ *Nach dem Push*).

**Das Startseiten-Video ist ein anderes** und bleibt, wo es ist: `index.html`, Sektion
*Intro-Video (Pitch)*, YouTube-ID `lLgcKqhHOrU`, „Warum Galvaniken auf Daten statt Bauchgefuehl
setzen" (2 Minuten). **Kein zweites Video dieser Art auf die Startseite** — zwei Videos teilen die
Aufmerksamkeit; die Startseite bekommt einen Verweis auf `demo.html`, nicht das Video selbst.

**Ausnahme: kurze Erklaervideos in den Angebotskarten** *(Stefan, 16.11.2026: „bei den zwei
Einstiegen … ganz kurz erklaert und dann Erstgespraech buchen darunter")*. Je Einstieg
(Standortanalyse, Erstanalyse) ein gezeichnetes Video aus dem LinkedIn-Beitragsprozess (4:5,
unter 60 s, stumm verstaendlich), **selbst gehostet** in `assets/video/<name>.mp4` mit
`<name>-poster.webp` (540 × 675) — kein YouTube, also kein Fremd-Request und kein Consent-Thema.
**Vertont seit 15.12.2026** *(Stefan: Standardstimme Christoph, Inhalt entlang der Einblendungen)*:
je Abschnitt der Szene ein Satz, Azure-Stimme (Pflicht nach aussen), -14 LUFS; das Bild haelt vor
einem Uebergang, bis der Satz zu Ende ist (Standortanalyse 59 s, Erstanalyse 58 s statt 47/46 s).
Quelle: `Build/szene/szene.html` + `sprechtext.json` in den LinkedIn-Beitragsordnern
`2026-11-18_1002_Use Cases mit Business Case_gepostet` bzw. `2026-11-25_1002_Erstanalyse_gepostet`
(SharePoint `01_LinkedIn/2026/`); neu bauen mit `BD/scripts/szene_video.py "<…>/Build/szene"
--kante 1080 --hoehe 1350 --sprechtext "<…>/sprechtext.json" --ziel assets/video/<name>.mp4`.
Aendert sich die Dauer, Etikett „Video ansehen · n s" und `aria-label` in beiden Seiten mitziehen.
**Auf den ersten Blick als Video erkennbar** *(Stefan, 16.11.2026)*: Baustein `.ev` (CSS in
`base.css`, Verhalten in `assets/js/erklaervideo.js`) — grosser Play-Knopf mit „Video ansehen ·
n s" als Overlay, ganzer Bereich klickbar, Klick spielt von vorn mit nativen Controls **und Ton**.
**Stumme Vorschau ohne Klick:** am Bildschirm beim Mouseover, am Handy sobald das Video zu 60 %
sichtbar ist; dabei der Hinweis „▶ Klicken zum Ansehen mit Ton". Bei `prefers-reduced-motion` nur der Knopf. Nie zwei
gleichzeitig, `preload="none"` bis zur ersten Interaktion. Steht in `index.html` (`.angebot-video`,
eigene Zeile im Subgrid der Karten) und `leistungen.html` (`.fvideo`), jeweils direkt vor Text,
Preis und „Erstgespraech buchen". Messung im Skript selbst: Klick-Start `video-<data-video>`,
Vorschau `video-vorschau` (einmal je Seitenaufruf). **Englische Seiten bekommen die Videos nicht**
— Bildtexte sind deutsch.

**Live-Demo-Video auf `agentic-ai.html`** *(Stefan, 15.12.2026)*: seit dem Abend desselben Tages
direkt unter dem Kopf (`#video`, Aufbau oben), vorher beim Beispiel „Anlage beschreiben, Zwilling
entsteht" (`#live-demo`, dort steht nur noch die Skizze) - die vertonte Serie „Verzinkung Musterfirma"
V1 + V2 Ishikawa, Stimme Christoph (Azure). **Stand 23.12.2026 (Neubau gegen den Videostandard,
freigegeben Stefan 23.12., OP-179; Ausloeser: vier stumme Strecken 5,6-8,6 s im Video vom 16.12.):**
Inhalt wie die Fassung vom 16.12. (Neubau nach OP-57 bis OP-60), jetzt ohne stumme Strecke ueber 5 s
(laengste 4,8 s Titelkarte), die Stimme sagt die Reiterwechsel an; Homepage-Fassung 3:32 mit Live-Bau aus
dem Bauprotokoll, auf rund 12 s gerafft (`BD/areas/brand/videoprozess.md`), Untertitel
`zwilling-live-demo.vtt`, Sprungmarken 0 / 21 / 98 / 139 s.
Selbst gehostet als `assets/video/zwilling-live-demo.mp4` (720p, 5,5 MB, -14,2 LUFS; Kodierung einzig in
`demo_video.py web`) mit `zwilling-live-demo-poster.webp` (Bild aus dem Live-Bau, ohne
Algorithmennamen). Master `20261223_Live-Demo Zwilling Homepage.mp4` samt `.vtt` in
`06_Präsentationsmaterialien/Videos & Podcasts` (der vom 16.12. im Archiv daneben), Workshop-Fassung
`20261216_Lea baut einen digitalen Zwilling live_Workshop-Fassung.mp4` ebendort. **Bewusst kein `.ev`:** das Video
lebt vom Ton und ist dreieinhalb Minuten lang - keine stumme Vorschau, die die Datei vorab laedt, sondern
natives `<video controls preload="none">` in der gemeinsamen Buehne `.demo-buehne`.
Quelle: neue Demo-Serie ueber das Fach (`Typ: Demo`, `Video: ja`); Schnitt, Stimme und Web-Kodierung
nur nach `BD/areas/brand/videoprozess.md` § 5 Punkt 8 und § 9. Vor dem
Einbau Einzelbilder ansehen: nur Musterfirma und Beispieldaten. Kein englisches Gegenstueck
(`agentic-ai.html` hat keins, das Video ist deutsch).
**Homepage-Fassung** *(Stefan 16.12.2026, OP-58)*: kurzer Schluss nur mit „Ihr Mehrwert“ und „Wie es
weitergeht“ - `demo_video.py schnitt <Serienordner> --fassung homepage` (→ `Demo-Video Homepage.mp4`),
die Workshop-Fassung bleibt lang. **Sprungmarken** *(OP-59)*: `nav.demo-sprung` unter „Was Sie im Video
sehen“, Links mit `data-t` (Sekunden), Verhalten in `assets/js/site.js` (setzt die Zeit erst nach den
Metadaten, `preload="none"`), Klick misst `video-sprung`; Schalter `hidden` am `nav`. **Beim Videotausch
die `data-t` nachziehen** (Stellen: Auftrag = 0, Lea baut = Beginn Live-Aufbau, Wunsch Version 2 =
Marke Version 2, Nutzen = Marke „Ihr Mehrwert“; Zeiten: `demo_video.py web` meldet die Sprungmarken).
**Untertitel** *(OP-60)*: `<track kind="subtitles" srclang="de" label="Deutsch">` auf die `.vtt`,
die `demo_video.py web` neben das Video legt - bei jedem neuen Video **ohne `default`** (beim Start
aus, nie eingebrannt; Regel: Videoprozess § 1 Punkt 2); seit dem Tausch 23.12.2026 auch
`zwilling-live-demo` (die Bestandsausnahme mit `default` galt nur fuer das Video vom 16.12.). Schalter:
Zeile entfernen.

**Der Einseiter zum Weiterleiten** *(02.09.2026)*: `docs/anwendung-ueberblick.pdf`, verlinkt
**unter den drei Punkten**, bewusst **nicht** als Nebenweg unter dem CTA — dort konkurrierte er mit
dem Buchungs-Knopf. Zielgruppe sind Kollegen des Besuchers ohne fuenf Minuten fuer das Video: das
Blatt muss **allein stehen** (Video-Adresse, Kontakt, Ablauf). Erzeuger
`BD/templates/flyer-corporate/build_flyer_anwendung.py`, **nie im PDF nachbessern** (Pflichtstellen-
Pruefung: § *Projektstruktur*, `docs/`). **Aendert sich Video oder Seite, aendert sich das Blatt mit.**

**Messung:** Der CTA traegt `data-funnel="cta-demo-seite"`, derselbe Knopf oben im Hero seit
03.11.2026 `cta-demo-hero` (ein Zweck, ein CTA, zweimal gezeigt; darunter nur noch EIN Nebenweg,
`link-fehlerbild-demo`), der Videostart meldet sich als **`video-anwendung`** (aus
`data-video="anwendung"`; `consent.js` erfasst das erste YouTube-iframe der Seite, hier das einzige).
**Selbst gehostete Videos mit Controls** (Live-Demo auf `agentic-ai.html`) meldet `consent.js`
`wireEigeneVideos` seit 17.12.2026: `video-<data-video>` beim ersten Abspielen, `video-<data-video>-ende`
am Ende; vorher war der Start der Live-Demo ungemessen. Erklaervideos (`.ev`) bleiben bei `erklaervideo.js`.

## Aenderungsprozess

Wie eine Aenderung an dieser Website ablaeuft — von den Zahlen ueber die vier Gates bis zur Deploy-Bestaetigung — steht in [`AENDERUNGSPROZESS.md`](AENDERUNGSPROZESS.md). Er setzt auf `AGENTS.md` §5 auf und ergaenzt nur, was eine Website zusaetzlich braucht. Der monatliche Messlauf steht in `OPTIMIERUNG.md` (interne Doku).

## Qualitaetssicherung / Self-Check

**Bei groesseren Aenderungen an HTML/CSS/Layout IMMER vor dem Commit/Deploy:**

```bash
cd homepage
py _generate_layout.py          # Nav/Footer/FAB/Sticky aus Single-Source neu rendern
py _scripts/check_site.py        # Self-Check (0 Fehler = grün)
```

`_scripts/check_site.py` ist das "pyright der Homepage" (nur tinycss2; Pruefliste im Skript, u. a.
Layout-Marker **in Sync mit dem Generator** und englische Fassung auf deutschem Stand). Exit 1 bei
Fehlern -> nicht deployen. `check_inhalt.py` (Metadaten, Marker, Sitemap): `AENDERUNGSPROZESS.md` Gate 1.

Optionaler Gegencheck bei groesseren Umbauten (Node, kein Java):
`npx --yes htmlhint *.html` und `npx --yes html-validate *.html en/*.html`.

## Projektstruktur

```
homepage/
  index.html               Startseite (Predictive Quality, ein roter Faden); Sektionen: grep 'id="' index.html.
                           #ablauf = Startkarten und Wege (§ Stand der Website). KEINE Leistungs-Teaser-Karten.
  leistungen.html          Leistungsseite, handgeschrieben (Herleitung: interne Doku, README-herleitung.md). Anker:
                           § Regeln, Angebote; #standortanalyse/#erstanalyse = Landeabschnitt der LinkedIn-Links;
                           #fragen mit FAQPage-Schema; #potenzialfelder, #anwendungen, #bausteine stehen leer.
                           Je Angebot nur der Beispiel-Befund als PDF; Produktblaetter, Blanko-Angebote
                           unverlinkt in docs/ (gehen im Gespraech raus).
  demo.html                Landingpage fuer das Demo-Video (ein Zweck, ein CTA) — § Demo-Seite.
  ausbildung.html          Redirect-Stub auf leistungen.html (frueher Datenwerkstatt; seit 17.12.2026, REDIRECTS).
  forschung.html           Forschungsprojekte (FFG-Kleinprojekt, aws), aws-Jurytermin-Foto.
  ethik.html               Ethik & Werte (seit 27.10.2026, Nav nach "Über mich"): Haltung zu KI und
                           Beschaeftigung. Jede Zahl mit nummerierter Referenz am Seitenende (Herkunft:
                           interne Doku, README-herleitung.md). Kein Betrieb genannt, auch nicht umschrieben.
                           Abbildungen Inline-SVG/HTML.
  sicherheit.html          Compliance-Seite (indexiert, in Sitemap und Footer, bewusst NICHT in der Haupt-
                           navigation: PAGES-Eintrag mit None); eigenes Seiten-CSS (§ Architektur).
  ueber-mich.html          Vollständiges Profil + Bio + Nachweise-Galerie
  nachweise.html           Redirect-Stub auf ueber-mich.html#nachweise (Instant-Meta-Refresh + Canonical, KEIN noindex)
  en/                      Englische Fassung — § Englische Fassung. en/_quelle/ = deutscher Stand je
                           Uebersetzung fuer check_englisch.py (wegen des Unterstrichs nicht ausgeliefert).
  <alt-url>/, termin/      Redirect-Stubs auf die WordPress-Alt-URLs (Liste: REDIRECTS) und Kurzlinks wie
                           /termin -> Bookings-Erstgespraech (SHORTLINKS; noindex, kein canonical) — beide aus
                           _generate_redirects.py, nicht von Hand. Nur Pfade mit echtem Nachfolger; tote PDFs 404.
  impressum.html           Impressum (ECG/UGB) + Marken-Hinweis
  datenschutz.html         Datenschutzerklärung (DSGVO)
  404.html                 GitHub-Pages-Fehlerseite (noindex, nicht in Nav/Sitemap), faengt Alt-URLs der
                           WordPress-Zeit ab. NUR absolute Pfade (/assets/...), weil Pages sie auch fuer tiefe
                           Pfade wie /wp-content/uploads/... ausliefert; ohne Layout-Marker (Generator
                           erzeugt relative hrefs) und ohne JS.
  assets/                  img/ (Partnerlogos in kooperation/) · css/, js/site.js (§ Architektur) ·
                           js/consent.js = Opt-in-Consent-Gate für Microsoft Clarity + CTA-Funnel-Events
  _scripts/                check_site.py (vor jedem Deploy), check_inhalt.py, check_englisch.py, sitemap_pflegen.py;
                           Messung (clarity_daily.py, youtube_abrufe.py, wochenbericht.py) -> OPTIMIERUNG.md
  _generate_layout.py      Generator: Nav + Footer + WA-FAB + Sticky aus einer Quelle in die Marker-Bloecke aller Seiten
  _generate_redirects.py   Generator: Redirect-Stubs fuer WordPress-Alt-URLs (REDIRECTS-Dict = einzige Quelle) und Kurzlinks (SHORTLINKS)
  _generate_assets.py      Generator für Favicon/OG-Image (liest/schreibt assets/img/)
  credentials/             _generate_credentials.py (PDF -> JPG, § Deployment); thumbs/ Grid, full/ Lightbox
  docs/                    Belege zum Verlinken und Mitschicken; bewusst KEINE Einzelliste (driftet bei jedem
                           neuen Beleg). Wo welcher verlinkt ist: grep -o "docs/[a-z0-9_-]*\.pdf" *.html
                           Wird von Jekyll ausgeliefert -- hier nur, was oeffentlich sein darf. Die PDFs
                           kommen aus BD-Build-Skripten, NIE von Hand bearbeiten -- im Skript aendern, neu
                           bauen. Erzeuger: grep -rl "<dateiname>.pdf" in BD templates/, areas/, scripts/
                           (Angebots-Muster ohne Empfaenger, Nummer, Datum, IBAN, Unterschrift, Pruefung dort
                           UMGEKEHRT: Docstring angebot_bauen.py). NDA-Muster seit 09.11.2026 nicht mehr veroeffentlicht (Stefan:
                           Vertraulichkeit je Kunde in der Anbahnung einzeln vereinbart). Ausnahme:
                           unternehmenspraesentation_/company-presentation_secure-galvano-ai.pdf aus dem
                           Pitch-Deck-Master (SharePoint 01_Aussenauftritt/06_Praesentationsmaterialien/
                           Pitch Deck/03_Decks/_Werkzeuge/download_bauen.py, 00_LIESMICH.md "Zwei abgeleitete
                           Fassungen"). Dateinamen NICHT aendern -- consent.js bildet das Clarity-Ereignis
                           daraus. Jedes Skript prueft Seitenzahl und Pflichtstellen (overflow:hidden
                           schnitt einmal die Fusszeile lautlos ab).
  fonts/                   fonts.css + Montserrat/Open Sans als WOFF2 (latin, latin-ext), OFL
  favicon.ico, apple-touch-icon.png  Browser-Tab- und iOS-Icon (im Root — Konvention)
  CNAME                    Custom Domain Config — nicht löschen, sonst verliert Pages die Custom Domain
  _config.yml              Nur exclude: haelt README/AENDERUNGSPROZESS aus der Auslieferung — nie docs/ eintragen
  robots.txt               Crawler-Erlaubnis
  sitemap.xml              Google Sitemap. Welche URL hineingehoert, ist Handarbeit; die lastmod-Daten nicht
                           (_scripts/sitemap_pflegen.py), und check_site.py Check 8 haelt die Liste gegen
                           noindex und fehlende Dateien.
```

## Search Console / Indexierung

> Monatlicher Optimierungslauf (Clarity + Search Console, Kennzahlen, Entscheidungsregeln,
> Zugaenge): `OPTIMIERUNG.md` (interne Doku). Hier nur die Indexierungs-Sonderfaelle.

Der Bericht **Seitenindexierung** meldet regelmaessig „nicht indexierte Seiten". Die
meisten Eintraege sind **Soll-Zustand**, kein Defekt. Einordnung vor jeder Reaktion:

| Meldung | Ursache | Zu tun |
|---|---|---|
| **Nicht gefunden (404)** | **Zwei** Quellen. (a) Alt-URLs der WordPress-Installation bei IONOS, mit dem Vertragsende **02.06.2026** weg. (b) Eigene, einmal ausgelieferte Dateien, die inzwischen entfernt wurden — die Liste holt `git log --diff-filter=D --name-only -- "*.html" "*.pdf" "*.jpg"` und die Gegenprobe, ob die Datei heute noch existiert. Kein **Link im Repo** zeigt je darauf, das prueft `check_site.py`. | Zweiteilen: URL **mit** heutigem Pendant -> Redirect-Stub in `_generate_redirects.py`. URL **ohne** Pendant (tote PDFs und Bilder, `/wp-*.php`-Bot-Scans, vom Auftritt genommene Werkzeugseiten) -> nichts tun, 404 ist der korrekte Endzustand. Eine Weiterleitung auf eine bewusst verborgene Nachfolgeadresse ist **keine** Option. |
| **Durch „noindex"-Tag ausgeschlossen** | Keine Seite in der Sitemap traegt `noindex` — `check_site.py` Check 8 prueft das in beide Richtungen, auch die Umkehrung (die drei verborgenen Seiten `termin/`, `li/`, `en/li/` duerfen dort nicht auftauchen). Was im **Sitemap**-Bericht trotzdem hier landet, sind Adressen, die Google aus einer Sitemap kennt und die heute 404 liefern: GitHub Pages serviert dafuer `404.html`, und die traegt `noindex`. Gleiche Wurzel wie die Zeile darueber. | Nichts. Steht eine URL betroffen da, die **wirklich in `sitemap.xml`** liegt, ist es ein Defekt — dann schlaegt Check 8 an. |
| **Alternative Seite mit richtigem kanonischen Tag** | `/index.html` vs. `/` — Canonical zeigt korrekt auf `/`. | Nichts. |
| **Gecrawlt / Gefunden – zurzeit nicht indexiert** | Googles Qualitaets-/Budget-Entscheidung, kein technischer Fehler. Einziger echter SEO-Hebel im Bericht. | Betroffene URL in der URL-Pruefung ansehen, Inhalt schaerfen (eigenstaendiger Text, interne Verlinkung), dann **„Indexierung beantragen"**. Nicht wiederholt beantragen. |

**„Behebung validieren" bei 404 nicht klicken.** GSC validiert nur gegen 200/Redirect. Solange
auch nur eine legitim tote URL in der Gruppe steckt, schlaegt der Lauf zwangslaeufig fehl — das
erklaert den Status „Fehlgeschlagen" vom 25.07.2026, nicht ein Defekt auf der Seite. Google dropt
solche URLs nach ~4–8 Wochen selbst; schneller: `Entfernungen → Neuer Antrag → Praefix` fuer `…/wp-content/`.

**Redirects auf GitHub Pages.** Server-seitige 301 gibt es nicht. Google behandelt den
**Instant-Meta-Refresh** (`content="0; url=…"`) laut Doku als permanenten Redirect und nennt ihn
ausdruecklich als Ersatz, wenn server-seitige Redirects nicht implementierbar sind. Genau das
erzeugt `_generate_redirects.py` — plus `rel=canonical` und einen sichtbaren Link als No-JS-Fallback.

**Kein `noindex` auf Redirect-Stubs.** `noindex` blockt die URL komplett aus der Suche und
verhindert damit, dass Google den Refresh ueberhaupt als Redirect verarbeitet; zusammen mit
`rel=canonical` sind es widerspruechliche Signale. `noindex` gehoert nur auf zurueckgestellte
**Inhalts**seiten mit Self-Canonical.

**Sitemap:** `lastmod` zieht `py _scripts/sitemap_pflegen.py` aus dem letzten Commit je Datei
(`--pruefen` schreibt nicht), `check_site.py` warnt bei veralteten Werten — die kosten
Crawl-Prioritaet, ein pauschales „heute" verbrennt sie. Anlass fuer Skript statt Textvorgabe: am
22.10.2026 waren alle 13 Daten veraltet, das aelteste um 3,5 Monate.

## Domains, DNS, Konten und externe Dienste

Steht in der internen Doku (`infrastruktur.md`, § *Interne Doku* oben) — DNS-Soll-Stand,
Mail-Authentifizierung, „Was bricht was", Routine-Check, Dienste und Konten. **In diesem Repo
stehen keine Konten, Verträge, Zugangswege oder internen Ablagepfade** (öffentlich lesbar).

## Corporate Design Assets

Logos (`logo.png` groß, `logo_header.png`) und `corporate_design.md` liegen in `BD/areas/brand/`, Farben
und Schriften der Website § *Architektur*; Quelle des Porträts: interne Doku.

## Buchungslinks

Gepflegt wird in `_generate_layout.py`: `BOOKING_URL` (deutsche Seiten) und `BOOKING_URL_EN`
(`/en/`-Seiten, eigener englischer Dienst). Die Website verlinkt nur diese beiden Dienst-Direktlinks,
nie die Sammel-Buchungsseite. Einrichtung und Pflege der Dienste: interne Doku.

## Deployment

Push auf `main` → GitHub Pages deployed automatisch (~1 Min).

```bash
cd homepage
git commit -m "Beschreibung" -- <nur die eigenen Dateien>   # nie -A, fremde Arbeit bleibt draussen (AGENTS.md §5)
git push
```

**KEIN GPG-Signing in diesem Repo** (reines Content-Repo, lokal `commit.gpgsign false`) — kein Yubikey-PIN-Dialog.

### Nach dem Push: Deploy bestätigen *(Regel seit 26.08.2026, Stefan)*

`check_site.py` prüft die **Dateien vor** dem Push, nicht, was live steht (Anlass: Deploy-Panne
02.07.2026, § *Fallstricke*). **Pflicht — ein Befehl, fünf Sekunden:**

```bash
cd homepage && gh run list --limit 1
# erwartet: completed  success  pages build and deployment
```

Steht dort `failure` oder hängt der Lauf: **nicht neu pushen**, sondern die Anti-Patterns
unten lesen. Ein zweiter Push auf denselben Fehler kostet nur Zeit.

**Zusätzlich in den Browser — nur, wenn sich sichtbar etwas geändert hat** (Layout, CSS, Assets,
Textbausteine, generierte Seiten): nach rund einer Minute die Seite **live** öffnen — Änderung da,
Navigation und Footer unverändert, keine neuen Konsolenfehler; bei Layout und Design **ein
Bildschirmfoto ansehen** (der Strukturbaum zeigt keine verrutschten Abstände oder falschen Farben).

**Bei reinen Text- oder Doku-Änderungen entfällt die Browser-Runde.** **Das Ergebnis wird
gemeldet**, auch wenn alles passt; eine stille Prüfung ist keine.

### GitHub Pages — bekannte Fallstricke (Anti-Patterns)

*Aus der Deploy-Panne 2026-07-02 gelernt (Verlauf: `README-herleitung.md` (interne Doku)): **der `build`-Job gelingt praktisch immer — es scheitert nur der `deploy`-Job, und zwar GitHub-seitig.***

1. **Zuerst herausfinden, WAS failt — Build oder Deploy.** Der Legacy-Endpoint `pages/builds/latest` ist laggy/irreführend. Autoritativ ist der Actions-Run:
   ```bash
   RID=$(gh api "repos/secure-galvano-ai/homepage/actions/runs?per_page=1" --jq '.workflow_runs[0].id')
   gh api "repos/secure-galvano-ai/homepage/actions/runs/$RID/jobs" --jq '.jobs[] | "\(.name): \(.conclusion)"'
   gh run view "$RID" --log-failed | tail -30
   ```
   - `deploy` + `Deployment cancelled` → **Concurrency** (Punkt 3).
   - `deploy` + `Timeout reached, aborting!` → **Pages-Backend-Timeout** (GitHub-seitig, transient) → abwarten + EINMAL neu deployen.
   - `deploy` + `HttpError: No server is currently available` (503) → **Zombie-Queue** (Punkt 2).
2. **Zombie-Queue: Run steht ewig auf `queued` und lässt sich nicht canceln → `POST /pages/builds`.**
   *Belegt 17.08.2026* (Verlauf: `README-herleitung.md` (interne Doku)): nach einem 503 im `deploy`-Job;
   weder Warten noch `gh run rerun --failed` half, nur ein frisch angestoßener Legacy-Build:
   ```bash
   gh api --method POST repos/secure-galvano-ai/homepage/pages/builds
   sleep 150 && gh api repos/secure-galvano-ai/homepage/pages/builds/latest --jq '.status'
   ```
   **Abgrenzung zu Punkt 3:** Läuft ein Deploy noch oder wartet er regulär → Finger weg, jeder
   Trigger cancelt ihn. Hängt er als Zombie (`queued`, nicht cancelbar, > 30 Min) → dieser POST.
   `githubstatus.com` ist keine Entscheidungsgrundlage (meldete „operational").
3. **NIEMALS mehrere Pages-Deploys schnell hintereinander triggern.** Die Concurrency-Gruppe `pages` hat **Queue-Tiefe 1** — jeder neue Deploy **cancelt den vorher wartenden**. Rapides `git push` + wiederholtes `gh api --method POST .../pages/builds` erzeugt eine Kaskade aus `Deployment cancelled`/`failure`. → **EINMAL pushen, dann 2–10 Min ungestört warten. Nicht nachtreten.**
4. **Bei Fehler zuerst die LIVE-Seite prüfen, nicht blind retrien** (letzter guter Build bleibt live, meist schon korrekt): `curl -s https://secure-galvano-ai.com/ | grep -o '<h1>[^<]*'`
5. **`.nojekyll` NICHT reflexartig hinzufügen.** Der Jekyll-`build` gelingt hier (getestet); `.nojekyll` löst das Deploy-Problem NICHT und liefert zusätzlich `_generate_*.py` **öffentlich** aus (Jekyll schließt `_`-Dateien sonst aus). → **ohne `.nojekyll` bleiben.**
6. **Kein `{{ … }}` / `{% … %}` im HTML** — Jekyll/Liquid parst das und failt den *Build* (war hier NICHT die Ursache, ist aber die klassische echte Build-Bremse).

Favicon/OG-Image neu generieren: `py _generate_assets.py`. Nachweise neu rendern (Quell-PDF geändert, Ablageort: interne Doku):
`py credentials/_generate_credentials.py` — dort auch Seitenauswahl, Metadaten und
Reihenfolge. Schwärzungen (Liste `REDAKTIONEN`) gehören in den Erzeuger, nicht ins fertige Bild
(`CLAUDE.md` §1 *Dokumentation*).

## WhatsApp-Kontakt — abgeschaltet seit 07.09.2026

Floating-Button **entfernt** (Stefan) — die private Mobilnummer im Klartext brachte laufend
Phishing-Anfragen. Auch `telephone` ist aus dem Schema.org-Block; **keine Telefonnummer mehr auf der
Website** (§ 5 ECG erfüllt die E-Mail im Impressum), Kontakt über Buchung + mailto. `_generate_layout.py`
rendert den `wa-fab`-Block leer, Marker, CSS und `consent.js`-Logik bleiben liegen; zurück über
`render_wa_fab()` (die Nummer liegt bewusst nicht im Repo).
