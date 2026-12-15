"""Render the shared layout chrome (nav, footer, WhatsApp-FAB, Sticky-CTA) from
one source into every page.

Single source of truth = the data below (NAV_LINKS, FOOTER_LINKS, BOOKING_URL, the
FAB/Sticky constants). Running this script rewrites the marked regions on each page
in PAGES, so nav and footer can never drift apart again. The output is committed as
plain HTML -> stays crawlable and works without JavaScript.

BOOKING_URL wirkt ueber die Marker hinaus: `sync_booking_links` zieht JEDEN
Buchungslink der Seite nach, auch die CTAs mitten im Inhalt. Ein Dienstwechsel in
Bookings ist damit eine Zeile hier plus ein Lauf -- nicht mehr 23 Fundstellen in
neun Dateien. Die Seiten unter en/ bekommen BOOKING_URL_EN (eigener englischer Dienst).

Usage:
    py _generate_layout.py

Add a nav entry            -> edit NAV_LINKS, re-run.
Bring a page into the set  -> add the four marker pairs to its <body>, list it in
                              PAGES, re-run. The markers are:
    <!-- BEGIN nav -->            <!-- END nav -->
    <!-- BEGIN wa-fab -->         <!-- END wa-fab -->
    <!-- BEGIN sticky-cta -->     <!-- END sticky-cta -->
    <!-- BEGIN footer -->         <!-- END footer -->

English pages (en/, since 2026-10-12) get the same chrome in English plus two
head blocks: `hreflang` (language pairs for Google, also on the German partner)
and `styles` (the German page's <style> block, copied 1:1 so the layout never
drifts). Which German page belongs to which English page: PAIRS. Whether the
English TEXT still matches the German one is checked by _scripts/check_englisch.py.

Never edit the HTML between the markers by hand -- it is overwritten on the next
run. Styling for all of it lives in assets/css/base.css, behaviour in
assets/js/site.js.
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).parent

# Dienst-Direktlink statt Sammel-Buchungsseite (14.09.2026): Auf dem Buchungskalender
# liegen zwei Dienste. Die Sammelseite zwingt den Besucher damit zu einer Auswahl
# zwischen zwei fast gleichen Terminen -- der Direktlink fuehrt ihn ohne Umweg in den
# einen, der gepflegt wird. Herkunft: Bookings -> Dienste -> Dienstbuchungsseite.
# Den Anhang "?ismsaljsauthenabled" beim Kopieren abschneiden, er stammt aus der
# angemeldeten Sitzung und gehoert nicht in einen oeffentlichen Link.
# Massgeblich ist `Business Development/areas/stammdaten.yaml` (kontakt.buchung); der
# Konsistenzpruefer dort meldet jede abweichende Fassung in diesem Repo (seit 24.09.2026).
BOOKING_URL = (
    "https://outlook.office.com/book/DatenintegrationKIEntwicklung@rvh.at/s/"
    "DdIPgTj7-0ymr6eHc38SQg2"
)
# Englische Seiten buchen einen eigenen Dienst (15.10.2026, Stefan): Bookings richtet sich
# nicht nach der Browsersprache, sondern nach der Sprache des Dienstes -- Oberflaeche,
# Bestaetigungsmail und Fragen kaemen sonst deutsch. Dienst `secure galvano ai - free intro
# call`, Sprache English (United States), sonst eine Kopie des Erstgespraechs.
# Massgeblich `stammdaten.yaml` (kontakt.buchung_en).
BOOKING_URL_EN = (
    "https://outlook.office.com/book/DatenintegrationKIEntwicklung@rvh.at/s/"
    "ZivH8iyBokGAiByKXkWuqA2"
)
# WhatsApp-FAB abgeschaltet am 07.09.2026 (Stefan): der Button trug die private
# Mobilnummer im Klartext auf jeder Seite -- maschinell abgreifbar und seither
# Quelle laufender Phishing-Anfragen von unbekannten Nummern. Die Marker bleiben in
# den Seiten stehen, der Block wird leer gerendert; damit ist der Knopf ueber diese
# eine Konstante wieder aktivierbar, ohne dass eine Nummer im Repo liegt.
# Kontaktweg bleibt Erstgespraech-Buchung + mailto.

# --- Nav: one canonical link set; `active` per page highlights the current one -
# (href, label) — the Erstgespraech-CTA is appended separately.
NAV_LINKS = [
    ("leistungen.html", "Leistungen"),
    # Seit 04.12.2026 (Stefan): Begleitung in die agentische KI als eigener Reiter direkt
    # nach "Leistungen" -- das Thema ist das zweite Standbein neben der Datenauswertung.
    # Sechs Eintraege plus Knopf; Hamburger-Grenze in base.css mitpruefen.
    ("agentic-ai.html", "Agentic AI"),
    # "Demo" steht bewusst an zweiter Stelle: Reihenfolge nach der Kaufentscheidung --
    # was macht ihr, wie sieht das aus, wer seid ihr. Vier Eintraege plus CTA liegen im
    # empfohlenen Rahmen von vier bis sechs (31.08.2026).
    # Seit 15.12.2026 (Stefan) heisst der Reiter "Machine Learning" -- Gegenstueck zu
    # "Agentic AI", beide Demo-Bereiche gleich aufgebaut. Adresse bleibt demo.html.
    ("demo.html", "Machine Learning"),
    # "Datenwerkstatt" (ausbildung.html) seit 03.11.2026 nicht mehr in Nav und Fuss (Stefan:
    # Fokus auf die Werkzeuge zur Fehlerursachenanalyse). Die Seite bleibt erreichbar, aber
    # noindex und ohne Verweis. Wieder aufnehmen: README § Architektur.
    ("ueber-mich.html", "Über mich"),
    # Seit 27.10.2026 (Stefan): eigener Reiter fuer die Haltung zu KI und Beschaeftigung --
    # nach "Ueber mich", weil es die Werte der Person hinter dem Angebot sind. Fuenf
    # Eintraege plus CTA (seit 03.11.2026 ohne Datenwerkstatt).
    ("ethik.html", "Ethik &amp; Werte"),
    ("forschung.html", "Forschung"),
]

# --- Footer: full cross-link set (label, href, new_tab) ----------------------
FOOTER_LINKS = [
    ("Startseite", "index.html", False),
    ("Leistungen", "leistungen.html", False),
    ("Agentic AI", "agentic-ai.html", False),
    ("Machine Learning", "demo.html", False),
    ("Über mich", "ueber-mich.html", False),
    ("Ethik &amp; Werte", "ethik.html", False),
    # "Sicherheit (PDF)" entfernt am 12.10.2026: Das PDF hatte keine Quelle mehr und trug
    # zwei ueberholte Aussagen (Commit-Signatur, NIS2-Frist DE). sicherheit.html ist die
    # gepflegte Fassung desselben Inhalts.
    ("Forschung", "forschung.html", False),
    # Seite ist seit 11.08.2026 wieder indexiert: Compliance (NIS2 ab 10/2026, AI Act)
    # ist im Verkauf ein echter Einwand und diese Seite die einzige Antwort darauf.
    # Bewusst nur im Footer, nicht in der Hauptnavigation -- der Fokus-Umbau vom
    # 30.07.2026 soll nicht wieder verwaessert werden.
    ("Sicherheit", "sicherheit.html", False),
    ("Impressum", "impressum.html", False),
    ("Datenschutz", "datenschutz.html", False),
]
# Bewusst ein Verweis statt einer Schutzzusage: "Personenbezogene Daten sind gemaess der
# DSGVO geschuetzt" ist eine pauschale Rechtsaussage im Footer, die niemand pruefen kann und
# die im Streitfall gegen uns ausgelegt wird. Der Verweis auf die Datenschutzerklaerung ist
# rechtlich sauberer und sagt inhaltlich mehr. Geaendert 11.08.2026.
FOOTER_COPY = (
    "Hinweise zur Verarbeitung personenbezogener Daten finden Sie in der "
    '<a href="datenschutz.html">Datenschutzerklärung</a>. '
    "&copy; 2025&ndash;2026 secure-galvano-ai"
)

# --- Pages that carry the layout markers; value = active nav href (or None) ---
PAGES = {
    "index.html": None,
    "leistungen.html": "leistungen.html",
    # Seit 04.12.2026 (Stefan), nur deutsch -- nicht in PAIRS.
    "agentic-ai.html": "agentic-ai.html",
    # Seit 31.08.2026 mit eigenem Nav-Eintrag (Stefan). Die Seite behaelt die
    # Navigation bewusst -- sie ist Teil der Website, keine bezahlte Landingpage,
    # bei der man die Nav entfernen wuerde.
    "demo.html": "demo.html",
    # Seit 31.08.2026 hier statt handgepflegt: die Seite hatte den Demo-Eintrag
    # nicht mitbekommen, weil ihre Navigation als einzige nicht generiert wurde.
    "sicherheit.html": None,
    # Neu aufgebaut am 02.09.2026 -- vorher ein Redirect-Stub auf die Startseite.
    # Seit 03.11.2026 ohne Nav-Eintrag (noindex, nur noch fuer alte direkte Links).
    "ausbildung.html": None,
    "ueber-mich.html": "ueber-mich.html",
    "forschung.html": "forschung.html",
    "ethik.html": "ethik.html",
    "impressum.html": None,
    "datenschutz.html": None,
}

# --- Englische Fassung (Stefan, 12.10.2026: internationaler Auftritt, US-Markt) ---
# Nur die Seiten, die einen US-Besucher tragen: Startseite, Leistungen, Profil,
# Sicherheit. Demo, Datenwerkstatt und Forschung bleiben deutsch -- Videos und
# Unterlagen dort sind deutsch, eine englische Huelle um deutschen Inhalt waere
# ein leeres Versprechen. Impressum/Datenschutz bleiben deutsch und werden aus dem
# englischen Fuss mit "(German)" verlinkt.
# Kanonische Liste der Paare; check_englisch.py und check_site.py lesen sie von hier.
SITE = "https://secure-galvano-ai.com/"
PAIRS = {  # deutsche Seite -> englische Seite
    "index.html": "en/index.html",
    "leistungen.html": "en/services.html",
    "ueber-mich.html": "en/about.html",
    "sicherheit.html": "en/security.html",
    # 27.10.2026: die Haltung zu KI und Beschaeftigung gilt fuer jeden Markt gleich.
    "ethik.html": "en/ethics.html",
}
DE_OF = {en: de for de, en in PAIRS.items()}

NAV_LINKS_EN = [
    ("services.html", "Services"),
    ("about.html", "About"),
    ("ethics.html", "Ethics &amp; Values"),
]
FOOTER_LINKS_EN = [
    ("Home", "index.html", False),
    ("Services", "services.html", False),
    ("About", "about.html", False),
    ("Ethics &amp; Values", "ethics.html", False),
    ("Security", "security.html", False),
    ("Legal notice (German)", "../impressum.html", False),
    ("Privacy policy (German)", "../datenschutz.html", False),
]
FOOTER_COPY_EN = (
    "How personal data is processed is described in the "
    '<a href="../datenschutz.html">privacy policy</a> (in German). '
    "&copy; 2025&ndash;2026 secure-galvano-ai"
)
PAGES_EN = {
    "en/index.html": None,
    "en/services.html": "services.html",
    "en/about.html": "about.html",
    "en/security.html": None,
    "en/ethics.html": "ethics.html",
}


def is_en(page: str) -> bool:
    return page.startswith("en/")


def booking_url(page: str) -> str:
    return BOOKING_URL_EN if is_en(page) else BOOKING_URL


def page_url(page: str) -> str:
    """Oeffentliche URL einer Seite -- index.html ohne Dateinamen, wie im canonical."""
    return SITE + (page[: -len("index.html")] if page.endswith("index.html") else page)


def render_nav(active: str | None, page: str = "index.html") -> str:
    en = is_en(page)
    items = []
    for href, label in NAV_LINKS_EN if en else NAV_LINKS:
        cls = ' class="active"' if href == active else ""
        items.append(f'            <li><a href="{href}"{cls}>{label}</a></li>')
    # Sprachwechsel: auf das Gegenstueck, sonst auf die andere Startseite. Eigener
    # Marker, damit im Monatslauf sichtbar wird, wie viele wechseln.
    if en:
        items.append(f'            <li><a href="../{DE_OF.get(page, "index.html")}" class="nav-lang" '
                     'hreflang="de" lang="de" data-funnel="lang-de">DE</a></li>')
    else:
        items.append(f'            <li><a href="{PAIRS.get(page, "en/index.html")}" class="nav-lang" '
                     'hreflang="en" lang="en" data-funnel="lang-en">EN</a></li>')
    links = "\n".join(items)
    up = "../" if en else ""
    cta = "Book a call" if en else "Erstgespräch"
    marker = "cta-nav-en" if en else "cta-nav"
    menu = "Menu" if en else "Menü"
    return f"""<nav class="nav" id="nav">
    <div class="container nav-inner">
        <a href="index.html" class="nav-logo">
            <img src="{up}assets/img/logo.png" alt="secure galvano ai">
            <span>secure galvano ai</span>
        </a>
        <ul class="nav-links" id="navLinks">
{links}
            <li><a href="{booking_url(page)}" target="_blank" rel="noopener" class="nav-cta" data-funnel="{marker}">{cta}</a></li>
        </ul>
        <button class="nav-toggle" id="navToggle" aria-label="{menu}" aria-expanded="false">
            <span></span><span></span><span></span>
        </button>
    </div>
</nav>"""


def render_wa_fab() -> str:
    """Leerer Block seit 07.09.2026 -- siehe Kommentar bei BOOKING_URL."""
    return "<!-- WhatsApp-Kontakt deaktiviert (07.09.2026) -->"


def render_sticky_cta(page: str = "index.html") -> str:
    if is_en(page):
        label, marker = "Book a free intro call", "cta-sticky-en"
    else:
        label, marker = "Kostenloses Erstgespräch buchen", "cta-sticky"
    return f"""<div class="sticky-cta" id="stickyCta">
    <a href="{booking_url(page)}" target="_blank" rel="noopener" data-funnel="{marker}">{label}</a>
</div>"""


def render_footer(page: str = "index.html") -> str:
    en = is_en(page)
    items = []
    for label, href, new_tab in FOOTER_LINKS_EN if en else FOOTER_LINKS:
        attrs = ' target="_blank" rel="noopener"' if new_tab else ""
        items.append(f'                <li><a href="{href}"{attrs}>{label}</a></li>')
    cookie = "Cookie settings" if en else "Cookie-Einstellungen"
    items.append(f'                <li><a href="#" class="cookie-settings">{cookie}</a></li>')
    links = "\n".join(items)
    up = "../" if en else ""
    copy = FOOTER_COPY_EN if en else FOOTER_COPY
    return f"""<footer class="footer">
    <div class="container">
        <div class="footer-inner">
            <div class="footer-logo">
                <img src="{up}assets/img/logo.png" alt="secure galvano ai">
                <span>secure galvano ai</span>
            </div>
            <ul class="footer-links">
{links}
            </ul>
            <p class="footer-copy">{copy}</p>
        </div>
    </div>
</footer>"""


def render_hreflang(page: str) -> str:
    """Sprachpaar fuer Google. x-default zeigt auf Deutsch: die Firma sitzt in
    Oesterreich, wer keine passende Sprache hat, landet auf der Hauptfassung."""
    de = DE_OF.get(page, page)
    en = PAIRS[de]
    return (f'    <link rel="alternate" hreflang="de" href="{page_url(de)}">\n'
            f'    <link rel="alternate" hreflang="en" href="{page_url(en)}">\n'
            f'    <link rel="alternate" hreflang="x-default" href="{page_url(de)}">')


STYLE_RE = re.compile(r"<style>.*?</style>", re.DOTALL)


def render_styles(page: str) -> str:
    """Der erste <style>-Block im Kopf der deutschen Seite, unveraendert.

    Die Seiten tragen ihr CSS inline (CLS/LCP, README § Regeln, die dauerhaft gelten). Eine Kopie
    von Hand liefe beim ersten Umbau auseinander -- so zieht jeder Lauf sie nach.
    """
    de_text = (ROOT / DE_OF[page]).read_text(encoding="utf-8")
    head = de_text[: de_text.index("</head>")]
    m = STYLE_RE.search(head)
    if not m:
        raise SystemExit(f"Kein <style>-Block in {DE_OF[page]}")
    return "    " + m.group(0)


def expected_blocks(page: str) -> dict[str, str]:
    """Alle Bloecke, die der Generator in `page` schreibt. check_site.py prueft dagegen."""
    active = PAGES_EN[page] if is_en(page) else PAGES.get(page)
    blocks = {
        "nav": render_nav(active, page),
        "footer": render_footer(page),
        "wa-fab": render_wa_fab(),
        "sticky-cta": render_sticky_cta(page),
    }
    if page in PAIRS or page in DE_OF:
        blocks["hreflang"] = render_hreflang(page)
    if is_en(page):
        blocks["styles"] = render_styles(page)
    return blocks


# Pflichtbloecke: fehlen sie, bricht der Lauf ab. Die uebrigen nur, wo die Seite den
# Marker traegt (der Sticky-CTA z. B. steht nur auf einzelnen Seiten). hreflang und
# styles liefert expected_blocks() ohnehin nur fuer Seiten, die sie haben muessen.
REQUIRED = ("nav", "footer", "hreflang", "styles")


def inject(text: str, marker: str, inner_html: str) -> str:
    """Replace the content between the BEGIN/END markers for `marker`."""
    begin = f"<!-- BEGIN {marker} -->"
    end = f"<!-- END {marker} -->"
    pattern = re.compile(re.escape(begin) + r".*?" + re.escape(end), re.DOTALL)
    if not pattern.search(text):
        raise SystemExit(f"Marker '{marker}' not found")
    note = "<!-- AUTO-GENERATED by _generate_layout.py -- do not edit by hand -->"
    replacement = f"{begin}\n{note}\n{inner_html}\n{end}"
    return pattern.sub(replacement, text)


# Jeder Buchungslink auf der Website -- auch die CTAs mitten im Seiteninhalt, die
# ausserhalb der Marker-Bereiche stehen. Vorher stand die URL an 23 Stellen in neun
# Dateien; ein Dienstwechsel war damit eine Suchen-und-Ersetzen-Aktion, bei der genau
# eine vergessene Stelle den Besucher auf einen toten oder falschen Dienst schickt
# (belegt 14.09.2026). Jetzt gilt: BOOKING_URL ist die einzige Pflegestelle, der Lauf
# zieht den Rest nach. Bewusst KEIN JavaScript zur Laufzeit -- die Links muessen
# crawlbar bleiben und ohne JS funktionieren.
BOOKING_LINK_RE = re.compile(
    r'href="https://outlook\.office\.com/book/DatenintegrationKIEntwicklung@rvh\.at[^"]*"'
)


def sync_booking_links(text: str, url: str = BOOKING_URL) -> tuple[str, int]:
    """Point every Bookings link at `url`. Returns (text, changed_count)."""
    ziel = f'href="{url}"'
    treffer = [m for m in BOOKING_LINK_RE.finditer(text) if m.group(0) != ziel]
    return BOOKING_LINK_RE.sub(ziel, text), len(treffer)


def main() -> None:
    pages = list(PAGES) + list(PAGES_EN)
    print(f"Rendering shared layout into up to {len(pages)} pages...")
    updated, skipped = 0, []
    links_fixed = 0
    for filename in pages:
        path = ROOT / filename
        if not path.exists():
            raise SystemExit(f"Page not found: {filename}")
        text = path.read_text(encoding="utf-8")
        original = text
        # A page joins the system once it carries the markers; until then skip it
        # (keeps the rollout incremental instead of failing on un-migrated pages).
        if "<!-- BEGIN nav -->" not in text:
            skipped.append(filename)
            continue
        for marker, html in expected_blocks(filename).items():
            if marker in REQUIRED or f"<!-- BEGIN {marker} -->" in text:
                text = inject(text, marker, html)
        text, n_links = sync_booking_links(text, booking_url(filename))
        links_fixed += n_links
        if text == original:
            continue
        # LF like the repo; Windows would otherwise write CRLF and leave no-op diffs.
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"  updated {filename}" + (f" ({n_links} Buchungslinks nachgezogen)" if n_links else ""))
        updated += 1
    if skipped:
        print(f"  skipped (no markers yet): {', '.join(skipped)}")
    print(f"Done. {updated} updated, {len(skipped)} skipped, {links_fixed} Buchungslinks nachgezogen.")


if __name__ == "__main__":
    main()
