"""Render redirect stubs for the WordPress-era URLs that Google still crawls.

GitHub Pages serves static files only -- no server-side 301. Google documents
the instant `meta refresh` as the supported substitute: "Google Search
interprets instant meta refresh redirects as permanent redirects", and names it
the recommended fallback when server-side redirects are not implementable.
So each old path becomes <old-path>/index.html carrying:

    meta refresh 0  -> the browser moves immediately
    rel=canonical   -> the signal consolidation for Search
    a visible link  -> the documented no-JS/no-refresh fallback

Deliberately NO `noindex` here: noindex "will completely block the page from
Search" and would stop Google from processing the stub as a redirect at all --
canonical and noindex are conflicting signals on the same URL.

Only paths that have a real successor belong in REDIRECTS. Dead PDFs and
bot-scanned /wp-*.php probes stay 404 (correct terminal state, 404.html catches
the user side).

Usage:
    py _generate_redirects.py
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).parent

# old WordPress path (directory, served as /<key>/) -> (target URL, label)
REDIRECTS = {
    "impressum": ("/impressum.html", "Impressum"),
    "stefan-maier": ("/ueber-mich.html", "Über mich"),
    # Ziel ohne `index.html`: sonst zeigt der Canonical auf /index.html, das selbst auf /
    # kanonisiert -- eine Kette, und / ist die URL, die in der Sitemap steht.
    "kontakt": ("/#kontakt", "Kontakt"),
    "trusted-ai": ("/forschung.html", "Forschung & TÜV-Modellprüfung"),
    "data-analytics": ("/leistungen.html", "Leistungen"),
    # Datenwerkstatt-Seite, seit 03.11.2026 ohne Verweis, seit 17.12.2026 Weiterleitung
    # (Aufgabe 492): Sondierungsmails vom September verlinken die Adresse noch.
    # Schluessel mit .html wird als Datei geschrieben, nicht als Ordner.
    "ausbildung.html": ("/leistungen.html", "Leistungen"),
}

SITE = "https://secure-galvano-ai.com"

# Short links for messages (LinkedIn, mail): /<key>/ -> external target. Unlike REDIRECTS these
# are not page moves, so they carry noindex and no canonical. Booking URL mirrors
# `kontakt.buchung` in Business Development/areas/stammdaten.yaml -- change both together.
SHORTLINKS = {
    "termin": (
        "https://outlook.office.com/book/DatenintegrationKIEntwicklung@rvh.at/s/DdIPgTj7-0ymr6eHc38SQg2",
        "Terminbuchung",
    ),
    # Homepage-Links in LinkedIn-Beitraegen: ohne Kennung ist LinkedIn-Verkehr in Clarity nicht
    # von Direktaufrufen zu trennen (15.09.-20.10.2026: keine einzige LinkedIn-Sitzung erkennbar).
    # `linkedin_einplanen.py` haelt einen Beitrag mit nacktem Domainlink an.
    "li": ("/?utm_source=linkedin&utm_medium=beitrag", "Startseite"),
    "en/li": ("/en/?utm_source=linkedin&utm_medium=beitrag", "Startseite"),
}

SHORTLINK_TEMPLATE = """<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="robots" content="noindex">
    <meta http-equiv="refresh" content="0; url={target}">
    <title>{label} · secure galvano ai</title>
    <link rel="icon" href="/favicon.ico" type="image/x-icon">
</head>
<body>
    <p><a href="{target}">Weiter zur {label} &rarr;</a></p>
    <script>window.location.replace('{target}');</script>
</body>
</html>
"""

TEMPLATE = """<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta http-equiv="refresh" content="0; url={target}">
    <link rel="canonical" href="{site}{canonical}">
    <title>{label} — Weiterleitung · secure galvano ai</title>
    <meta name="description" content="Diese Adresse ist umgezogen. Der Inhalt liegt jetzt unter {label}.">
    <link rel="icon" href="/favicon.ico" type="image/x-icon">
    <style>
        body {{ font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; padding: 60px 24px; text-align: center; color: #1B2A4A; }}
        a {{ color: #2B5EA7; font-weight: 600; }}
    </style>
</head>
<body>
    <p>Diese Adresse ist umgezogen.</p>
    <p><a href="{target}">Weiter zu {label} &rarr;</a></p>
    <script>window.location.replace('{target}');</script>
</body>
</html>
"""


def main() -> None:
    print(f"Rendering {len(REDIRECTS)} redirect stubs...")
    for path, (target, label) in REDIRECTS.items():
        # canonical must not carry a fragment -- Google strips it anyway -- and must
        # not end in index.html: that URL canonicalises to / itself, so pointing at it
        # builds a canonical chain instead of naming the URL from the sitemap.
        canonical = target.split("#")[0]
        if canonical.endswith("/index.html"):
            canonical = canonical.removesuffix("index.html")
        out = ROOT / path if path.endswith(".html") else ROOT / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            TEMPLATE.format(target=target, canonical=canonical, label=label, site=SITE),
            encoding="utf-8",
            newline="\n",
        )
        print(f"  /{out.relative_to(ROOT).as_posix().removesuffix('index.html')} -> {target}")
    for path, (target, label) in SHORTLINKS.items():
        out = ROOT / path / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(
            SHORTLINK_TEMPLATE.format(target=target, label=label), encoding="utf-8", newline="\n"
        )
        print(f"  /{path}/ -> {target} (short link)")
    print("Done.")


if __name__ == "__main__":
    main()
