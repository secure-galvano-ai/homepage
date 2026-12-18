"""check_site.py — Self-Check fuer die statische Homepage.

Das "pyright/ruff der Homepage": faengt genau die Fehler ab, die beim Hantieren
mit vielen HTML-Seiten + geteiltem CSS entstehen. Zero-Dependency ausser
tinycss2 (CSS-Parser); fehlt es, wird der CSS-Parse-Check uebersprungen.

Checks (E = Error -> Exit 1, W = Warnung -> Exit 0):
  1. HTML wohlgeformt        (balancierter Tag-Stack, void/opaque-aware)   E
  2. CSS parst sauber        (base.css, jeder <style>-Block)               E
  3. var(--token) aufloesbar (gegen base.css :root + Seiten-eigenes :root)  E
  4. Layout-Marker           (nav/footer vorhanden + nicht leer)           E
  5. Generator-Sync          (Marker-Inhalt == _generate_layout-Ausgabe)   E
  6. Interne Links / Assets  (href/src auf lokale Datei existiert)         E
  7. Transliterations-Reste  (ae/oe/ue in Sichttext, kuratierte Ausnahmen) W
  8. Sitemap <-> noindex     (Widerspruch in beide Richtungen, lastmod)    E/W
  9. Oeffentliches Repo      (interne Doku, Angaben, Pfade in Textdateien) E
 10. Metadaten               (Personennamen in EXIF/XMP/IPTC/PDF-Info)     E

Aufruf:
    py scripts/check_site.py            # alle Root-*.html
    py scripts/check_site.py index.html # gezielt
"""

from __future__ import annotations

import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VOID = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link",
        "meta", "param", "source", "track", "wbr"}
# Transliterierte Staemme (ae/oe/ue statt ä/ö/ü) die im Deutschen fast NIE
# legitim sind -> hoch-signalhaft, im Gegensatz zu einem generischen ue-Scan
# (steuer, dauer, quelle, schauen enthalten legitim "ue"). Nur auf SICHTTEXT.
TRANSLIT_BAD = re.compile(
    r"\b(fuer|ueber|frueh|spaet|moeglich|koenn|muess|loesung|groess|qualitaet|"
    r"waehrend|gemaess|taetig|massnahme|natuerlich|oeffn|verfuegb|zusaetz|"
    r"geschaeft|staerk|faehig|aehnlich|buero|loesch|fuehr|hoeh|gebaeud|"
    r"vertraeg|einfuehr|durchfuehr|ausfuehr|erklaer|gehoer)[a-zäöüß]*",
    re.IGNORECASE)

errors: list[str] = []
warns: list[str] = []


def err(page: str, msg: str) -> None:
    errors.append(f"  [E] {page}: {msg}")


def warn(page: str, msg: str) -> None:
    warns.append(f"  [W] {page}: {msg}")


# ---- 1. HTML well-formedness -------------------------------------------------
class TagStack(HTMLParser):
    def __init__(self, page: str):
        super().__init__(convert_charrefs=True)
        self.page = page
        self.stack: list[tuple[str, int]] = []

    def handle_starttag(self, tag, attrs):
        if tag not in VOID:
            self.stack.append((tag, self.getpos()[0]))

    def handle_startendtag(self, tag, attrs):
        pass  # self-closing -> balanced

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        # pop to the matching open tag (tolerate optional-close tags like <p>,<li>)
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                del self.stack[i:]
                return
        err(self.page, f"</{tag}> ohne offenes <{tag}>")


def check_html(page: str, html: str) -> None:
    p = TagStack(page)
    try:
        p.feed(html)
    except Exception as e:  # pragma: no cover - parser rarely throws
        err(page, f"HTML-Parse-Fehler: {e}")
        return
    OPTIONAL = {"p", "li", "dt", "dd", "option", "thead", "tbody", "tr", "td", "th"}
    for tag, line in p.stack:
        if tag not in OPTIONAL:
            err(page, f"<{tag}> (Zeile {line}) nie geschlossen")


# ---- 2. CSS parses -----------------------------------------------------------
def check_css(page: str, css: str, where: str) -> None:
    try:
        import tinycss2
    except ImportError:
        return
    rules = tinycss2.parse_stylesheet(css, skip_whitespace=True)
    for r in rules:
        if r.type == "error":
            err(page, f"CSS-Fehler in {where}: {r.message}")
    if css.count("{") != css.count("}"):
        err(page, f"CSS-Klammern unbalanciert in {where} "
                  f"({css.count('{')} vs {css.count('}')})")


# ---- 3. token resolution -----------------------------------------------------
def defined_tokens(css_texts: list[str]) -> set[str]:
    toks: set[str] = set()
    for css in css_texts:
        for m in re.finditer(r"(--[a-zA-Z0-9-]+)\s*:", css):
            toks.add(m.group(1))
    return toks


# ---- 8. Sitemap <-> Indexierung ----------------------------------------------
# Die Search Console meldet den Widerspruch "Seite steht in der Sitemap, traegt
# aber noindex" als eigene Fehlerklasse -- und sie entsteht lautlos: eine Seite
# zurueckstellen heisst zwei Dateien aendern, die Sitemap wird dabei vergessen.
# Umgekehrt genauso: eine Seite ohne Datei bekommt von GitHub Pages die 404-Seite
# serviert, und die traegt noindex -- Google sieht also exakt denselben Befund.
SITE = "https://secure-galvano-ai.com"


def robots_meta(html: str) -> str:
    """Inhalt des robots-Meta-Tags in Kleinschreibung, '' wenn keines gesetzt ist."""
    tag = re.search(r'<meta\s+[^>]*name=["\']robots["\'][^>]*>', html, re.I)
    if not tag:
        return ""
    inhalt = re.search(r'content=["\']([^"\']+)["\']', tag.group(0), re.I)
    return inhalt.group(1).strip().lower() if inhalt else ""


def ist_weiterleitung(html: str) -> bool:
    """Redirect-Stub: Instant-Meta-Refresh statt eigenem Inhalt."""
    return bool(re.search(r'<meta\s+[^>]*http-equiv=["\']refresh["\']', html, re.I))


def ausgelieferte_seiten() -> list[Path]:
    """Jede HTML-Seite, die Jekyll ausliefert -- Unterstrich-Praefixe tun es nicht."""
    return sorted(
        p for p in ROOT.rglob("*.html")
        if not any(teil.startswith("_") for teil in p.relative_to(ROOT).parts)
    )


def check_indexierung(gen) -> None:
    sitemap = ROOT / "sitemap.xml"
    if not sitemap.exists():
        err("sitemap.xml", "fehlt -- robots.txt verweist darauf")
        return

    sys.path.insert(0, str(ROOT / "_scripts"))
    import sitemap_pflegen

    text = sitemap.read_text(encoding="utf-8")
    gelistet: dict[str, str] = {}  # Dateipfad relativ zur Wurzel -> URL
    for block in re.findall(r"<url>.*?</url>", text, re.DOTALL):
        treffer = re.search(r"<loc>\s*([^<\s]+)\s*</loc>", block)
        if not treffer:
            err("sitemap.xml", "<url>-Block ohne <loc>")
            continue
        url = treffer.group(1)
        if not url.startswith(SITE):
            err("sitemap.xml", f"URL zeigt nicht auf {SITE}: {url}")
            continue
        datei = sitemap_pflegen.datei_zu_url(url)
        gelistet[datei.relative_to(ROOT).as_posix()] = url
        if not datei.exists():
            err("sitemap.xml", f"{url} -> {datei.name} fehlt (Pages liefert die 404-Seite)")
            continue
        html = datei.read_text(encoding="utf-8")
        if "noindex" in robots_meta(html):
            err("sitemap.xml", f"{url} traegt noindex -- entweder noindex raus oder URL raus")
        if ist_weiterleitung(html):
            err("sitemap.xml", f"{url} ist ein Weiterleitungs-Stub und gehoert nicht hinein")
        alt = re.search(r"<lastmod>\s*([^<\s]+)\s*</lastmod>", block)
        neu = sitemap_pflegen.commit_datum(datei)
        if alt and neu and alt.group(1) != neu:
            warn("sitemap.xml", f"lastmod {url}: {alt.group(1)} statt {neu} "
                                "-> py _scripts/sitemap_pflegen.py")

    # Gegenrichtung: zurueckgestellte Seiten duerfen nicht in der Sitemap stehen,
    # und eine Inhaltsseite mit Navigationseintrag darf dort nicht fehlen.
    inhaltsseiten = set(getattr(gen, "PAGES", {})) | set(getattr(gen, "PAGES_EN", {})) if gen else set()
    for pfad in ausgelieferte_seiten():
        rel = pfad.relative_to(ROOT).as_posix()
        html = pfad.read_text(encoding="utf-8")
        verborgen = "noindex" in robots_meta(html)
        if verborgen and rel in gelistet:
            err(rel, "traegt noindex, steht aber in der Sitemap")
        if not verborgen and not ist_weiterleitung(html) and rel in inhaltsseiten \
                and rel not in gelistet:
            warn(rel, "indexierbare Inhaltsseite fehlt in der Sitemap")


# ---- helpers -----------------------------------------------------------------
def style_blocks(html: str) -> list[str]:
    return re.findall(r"<style>(.*?)</style>", html, re.DOTALL)


def marker_content(html: str, name: str):
    m = re.search(re.escape(f"<!-- BEGIN {name} -->") + r"(.*?)"
                  + re.escape(f"<!-- END {name} -->"), html, re.DOTALL)
    return None if m is None else m.group(1)


# ---- oeffentliches Repo: nichts Internes ---------------------------------------
# Seit 17.12.2026 liegt die interne Doku im privaten Repo (README § Interne Doku). Diese Pruefung
# haelt sie draussen: Anlass war eine Infrastruktur-Doku, die monatelang oeffentlich lesbar war,
# weil "wird nicht ausgeliefert" mit "ist nicht oeffentlich" verwechselt wurde. Sie sieht nur
# Pfade und wenige Muster in den Markdown-Dateien im Root, nicht den Verlauf.
INTERN_PFADE = ("OPTIMIERUNG.md", "_doku", "werkzeug/aufgaben")
INTERN_MUSTER = re.compile(
    r"admin\.microsoft\.com|my\.ionos\.|Kundennummer|Vertragsnummer|Tenant \*\*", re.I)
# Seit 18.12.2026 (Selbstaudit 17.12.): Pfade in den Rechner und in die privaten Bereiche des
# Instanz-Repos, in JEDER Textdatei (auch Skripte, Kommentare, _-Ordner - das Repo ist ganz
# oeffentlich). Anlass: credentials/_generate_credentials.py nannte den Pfad zum Lebenslauf-PDF.
# Erlaubt bleiben Verweise auf areas/brand, areas/homepage und areas/stammdaten.yaml.
# Trenner: "/" oder "\" im Pfadtext, aber auch zusammengesetzt (ROOT / "a" / "b", join("a", "b")).
_SEP = r"""(?:[\\/]|["']\s*[/,]\s*["'])"""
INTERN_PFAD = re.compile(
    rf"[A-Za-z]:{_SEP}Users{_SEP}|Desktop{_SEP}Coding{_SEP}|\S - Dokumente{_SEP}"
    rf"|(?:Business Development|\bBD){_SEP}(?:resources|instanz|areas{_SEP}(?:compliance|buchhaltung|vertrieb))\b")
TEXT_ENDUNGEN = {".py", ".md", ".html", ".txt", ".yml", ".yaml", ".js", ".css", ".json", ".xml"}


def textdateien(root: Path) -> list[Path]:
    """Was oeffentlich ist oder wird: getrackt plus neu, ohne .gitignore (dort lokal, z. B. _analytics)."""
    import subprocess

    try:
        namen = subprocess.run(
            ["git", "-C", str(root), "ls-files", "-z", "--cached", "--others", "--exclude-standard"],
            capture_output=True, check=True).stdout.decode("utf-8").split("\0")
        kandidaten = [root / n for n in namen if n]
    except (OSError, subprocess.CalledProcessError):  # kein Git (z. B. Test-Ordner): alles
        kandidaten = [p for p in root.rglob("*") if ".git" not in p.relative_to(root).parts]
    return sorted(p for p in kandidaten if p.suffix.lower() in TEXT_ENDUNGEN and p.is_file())


def check_oeffentlich() -> None:
    for pfad in INTERN_PFADE:
        if (ROOT / pfad).exists():
            err(pfad, "interne Doku im oeffentlichen Repo -> privates Repo (README § Interne Doku)")
    for md in sorted(ROOT.glob("*.md")):
        for m in INTERN_MUSTER.finditer(md.read_text(encoding="utf-8")):
            err(md.name, f"interne Angabe '{m.group(0)}' -> gehoert in die interne Doku")
    for datei in textdateien(ROOT):
        text = datei.read_text(encoding="utf-8", errors="replace")
        for m in INTERN_PFAD.finditer(text):
            zeile = text.count("\n", 0, m.start()) + 1
            err(datei.relative_to(ROOT).as_posix(),
                f"interner Pfad '{m.group(0)}' (Zeile {zeile}) -> neutralisieren, Pfad in die interne Doku")


# ---- Metadaten: keine fremden Namen in Bildern und PDFs ----------------------------------------
# Seit 18.12.2026 (KERN §1 Vor dem Veroeffentlichen schwaerzen); Bereinigen: _scripts/metadaten.py.
def check_metadaten() -> None:
    sys.path.insert(0, str(ROOT / "_scripts"))
    import metadaten

    for rel, befund in metadaten.pruefen(ROOT):
        err(rel, f"Metadaten {befund} -> py _scripts/metadaten.py bereinigen {rel}")


# ---- main --------------------------------------------------------------------
def main() -> int:
    base_css = (ROOT / "assets/css/base.css").read_text(encoding="utf-8")
    base_tokens = defined_tokens([base_css])

    check_css("base.css", base_css, "base.css")

    # generator sync
    sys.path.insert(0, str(ROOT))
    try:
        import _generate_layout as gen
    except Exception as e:  # pragma: no cover
        gen = None
        warn("_generate_layout", f"nicht importierbar ({e}) -> Sync-Check aus")

    args = sys.argv[1:]
    if args:
        pages = [ROOT / a for a in args]
    else:
        # Root-Seiten + die Redirect-Stubs aus _generate_redirects.py, damit ein
        # totes Redirect-Ziel genauso auffliegt wie ein toter interner Link.
        # Seit 12.10.2026 dazu die englische Fassung unter en/ (en/index.html steckt
        # schon im zweiten Muster, deshalb ueber eine Menge).
        # rglob statt glob: die Kurzlinks liegen zwei Ebenen tief (en/li/)
        # und sind sonst aus jeder Pruefung herausgefallen.
        pages = ausgelieferte_seiten()

    for path in pages:
        page = path.relative_to(ROOT).as_posix()
        html = path.read_text(encoding="utf-8")

        check_html(page, html)

        blocks = style_blocks(html)
        for i, css in enumerate(blocks):
            check_css(page, css, f"<style> #{i}")

        # token resolution: base + this page's own :root tokens
        page_tokens = base_tokens | defined_tokens(blocks)
        used = set(re.findall(r"var\((--[a-zA-Z0-9-]+)\)", html))
        for u in sorted(used - page_tokens):
            err(page, f"undefiniertes Token {u}")

        # base.css Pflicht fuer jede Seite mit generiertem Layout (17.12.2026: leistungen.html
        # und sicherheit.html luden sie nicht und trugen veraltete Kopien; aufgefallen erst,
        # als ein neuer gemeinsamer Baustein dort ungestylt blieb).
        if gen and (page in gen.PAGES or page in gen.PAGES_EN):
            if not re.search(r'<link href="(?:\.\./)?assets/css/base\.css" rel="stylesheet">', html):
                err(page, "laedt assets/css/base.css nicht -> <link> vor den <style>-Block setzen")

        # layout markers + generator sync
        if gen and (page in gen.PAGES or page in gen.PAGES_EN):
            for name, want in gen.expected_blocks(page).items():
                have = marker_content(html, name)
                required = name in gen.REQUIRED
                if have is None:
                    if required:
                        err(page, f"Marker '{name}' fehlt")
                    continue
                if not have.strip():
                    err(page, f"Marker '{name}' ist leer -> py _generate_layout.py")
                elif want.strip() not in have:
                    err(page, f"Marker '{name}' nicht in Sync -> py _generate_layout.py")

        # internal links / assets exist
        refs = re.findall(r'(?:href|src)="([^"#?][^"]*?)"', html)
        for ref in refs:
            if re.match(r"^(https?:|mailto:|tel:|data:|//|#)", ref):
                continue
            if "${" in ref or "{{" in ref:  # JS-Template / dynamischer Pfad
                continue
            rel = ref.split("#")[0].split("?")[0]
            # Root-absolute Pfade (/assets/...) zeigen auf die Site-Wurzel, nicht
            # auf das Laufwerk -- 404.html braucht sie, weil GitHub Pages sie fuer
            # beliebig tiefe Alt-URLs ausliefert.
            # Relative Pfade gelten ab dem Ordner der Seite, nicht ab der Wurzel --
            # en/services.html verweist mit ../assets/ auf die gemeinsamen Dateien.
            if rel.startswith("/"):
                target = (ROOT / (rel.lstrip("/") or "index.html")).resolve()
            else:
                target = (path.parent / rel).resolve()
            if not target.exists():
                err(page, f"toter Verweis: {ref}")

        # transliteration in visible text (strip comments/scripts/styles/tags;
        # comments + class names are legit ASCII, only user-facing text counts)
        visible = re.sub(r"<!--.*?-->", "", html, flags=re.DOTALL)
        visible = re.sub(r"<(script|style)[^>]*>.*?</\1>", "", visible, flags=re.DOTALL)
        visible = re.sub(r"<[^>]+>", " ", visible)
        for m in TRANSLIT_BAD.finditer(visible):
            warn(page, f"moegliche Transliteration: '{m.group(0)}'")

    # Sitemap und noindex gegeneinander (seit 22.10.2026) -- nur im Vollauf, der
    # Befund gilt fuer die Site als Ganzes, nicht fuer eine einzelne Seite.
    if not args:
        check_indexierung(gen)
        check_oeffentlich()
        check_metadaten()

    # Englische Fassung gegen die deutsche (seit 12.10.2026). Hier eingebunden, damit
    # Gate 1 sie nicht vergessen kann -- Einzelheiten in check_englisch.py.
    if not args:
        sys.path.insert(0, str(ROOT / "_scripts"))
        import check_englisch
        for befund in check_englisch.pruefe():
            err("en/", befund)

    print(f"check_site: {len(pages)} Seiten geprueft")
    for line in warns:
        print(line)
    if errors:
        print(f"\nFEHLER ({len(errors)}):")
        for line in errors:
            print(line)
        return 1
    print("OK — keine Fehler.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
