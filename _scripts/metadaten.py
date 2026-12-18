"""metadaten.py - Personennamen in Bild- und PDF-Metadaten finden und entfernen.

KERN §1 "Vor dem Veroeffentlichen schwaerzen": fremde Klarnamen gehoeren nicht in die
Metadaten ausgelieferter Dateien. Anlass (Selbstaudit 17.12.2026): Das Portraet und zwei
fremd erzeugte PDFs (Fachartikel, Verbandsheft) trugen den Namen des Fotografen in
EXIF/XMP/IPTC. Fremd erzeugte Dateien haben keinen eigenen Erzeuger im Repo - dieses
Skript ist ihr Erzeuger-Schritt: einmal laufen lassen, bevor die Datei ins Repo kommt.

    py _scripts/metadaten.py pruefen              # alle ausgelieferten Bilder/PDFs
    py _scripts/metadaten.py bereinigen <datei>   # verlustfrei, Bildpunkte unveraendert

Geprueft wird jedes Personenfeld (Urheber, Rechteinhaber, Autor, Credit); ein nicht leerer
Wert ist ein Befund, ausser er steht in ERLAUBT. JPEG: EXIF-, XMP- und IPTC-Segmente fallen
weg, die Bilddaten bleiben Byte fuer Byte gleich (ICC-Profil bleibt). PNG: Text-, XMP- und
EXIF-Chunks fallen weg. PDF: die Personenfelder im XMP werden geleert, /Author in der
Info ebenso; Seiteninhalt und Struktur (auch PDF/X) bleiben. WebP nur pruefen.

check_site.py ruft pruefen() im Vollauf auf; ein Befund ist dort ein Fehler.
"""

from __future__ import annotations

import io
import re
import struct
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENDUNGEN = {".jpg", ".jpeg", ".png", ".webp", ".pdf"}
# Eigene Angaben duerfen stehen bleiben (der Inhaber steht ohnehin im Impressum).
ERLAUBT = {"", "secure-galvano-ai", "stefan maier"}

# XMP-Felder, die eine Person (oder ein Fotostudio) nennen.
XMP_FELDER = ("dc:creator", "dc:rights", "pdf:Author", "photoshop:Credit",
              "photoshop:AuthorsPosition", "photoshop:CaptionWriter", "xmpRights:Owner",
              "tiff:Artist", "exif:Artist", "Iptc4xmpCore:CreatorContactInfo")
_FELD = "|".join(re.escape(f) for f in XMP_FELDER)
XMP_ELEMENT = re.compile(rf"<({_FELD})\b[^>]*>(.*?)</\1>", re.S)
XMP_ATTRIBUT = re.compile(rf"\b({_FELD})=\"([^\"]*)\"")
XMP_PAKET = re.compile(rb"<x:xmpmeta\b.*?</x:xmpmeta>", re.S)

EXIF_PERSON = {315: "Artist", 33432: "Copyright", 0x9C9D: "XPAuthor"}
IPTC_PERSON = {(2, 80): "By-line", (2, 110): "Credit", (2, 116): "Copyright", (2, 122): "Writer"}
PNG_TEXT_PERSON = {"author", "artist", "copyright", "creator", "credit"}


def _text(wert) -> str:
    if isinstance(wert, bytes):  # XPAuthor ist UTF-16, IPTC meist UTF-8
        kodierung = "utf-16-le" if wert[1:2] == b"\x00" else "utf-8"
        wert = wert.decode(kodierung, "replace")
    if isinstance(wert, (list, tuple)):
        wert = " ".join(_text(w) for w in wert)
    return re.sub(r"\s+", " ", str(wert).replace("\x00", "")).strip()


def _befund(feld: str, wert) -> str | None:
    text = _text(wert)
    return None if text.lower() in ERLAUBT else f"{feld}: {text[:60]}"


def xmp_befunde(xmp: bytes | str) -> list[str]:
    text = xmp.decode("utf-8", "replace") if isinstance(xmp, bytes) else xmp
    treffer = [(m.group(1), re.sub(r"<[^>]+>", " ", m.group(2))) for m in XMP_ELEMENT.finditer(text)]
    treffer += [(m.group(1), m.group(2)) for m in XMP_ATTRIBUT.finditer(text)]
    return [b for feld, wert in treffer if (b := _befund(f"XMP {feld}", wert))]


def xmp_leeren(xmp: bytes) -> bytes:
    """Leert die Personenfelder; Elementstruktur (rdf:Seq/rdf:li) bleibt fuer Validatoren."""
    def element_leeren(m: re.Match) -> str:
        innen = m.group(2)
        leer = re.sub(r">[^<]+<", "><", innen) if "<" in innen else ""
        return m.group(0).replace(innen, leer, 1)

    text = XMP_ELEMENT.sub(element_leeren, xmp.decode("utf-8"))
    text = XMP_ATTRIBUT.sub(lambda m: f'{m.group(1)}=""', text)
    return text.encode("utf-8")


# ---- Bilder ------------------------------------------------------------------------------------
def bild_befunde(pfad: Path) -> list[str]:
    from PIL import Image, IptcImagePlugin

    befunde: list[str] = []
    with Image.open(pfad) as im:
        exif = im.getexif()
        for tag, feld in EXIF_PERSON.items():
            if tag in exif and (b := _befund(f"EXIF {feld}", exif[tag])):
                befunde.append(b)
        xmp = im.info.get("xmp") or im.info.get("XML:com.adobe.xmp") or b""
        if xmp:
            befunde += xmp_befunde(xmp)
        for key, wert in im.info.items():
            if isinstance(key, str) and key.lower() in PNG_TEXT_PERSON and (b := _befund(f"PNG {key}", wert)):
                befunde.append(b)
        if im.format == "JPEG":
            iptc = IptcImagePlugin.getiptcinfo(im) or {}
            for key, feld in IPTC_PERSON.items():
                if key in iptc and (b := _befund(f"IPTC {feld}", iptc[key])):
                    befunde.append(b)
    return befunde


def jpeg_bereinigen(daten: bytes) -> bytes:
    """Entfernt APP1 (EXIF/XMP), APP13 (IPTC) und Kommentare; Scan-Daten bleiben identisch."""
    if daten[:2] != b"\xff\xd8":
        raise ValueError("kein JPEG")
    raus = bytearray(b"\xff\xd8")
    i = 2
    while i < len(daten):
        if daten[i] != 0xFF:
            raise ValueError(f"JPEG-Segment erwartet an Byte {i}")
        marker = daten[i + 1]
        if marker == 0xDA:  # Start of Scan: Rest unveraendert uebernehmen
            raus += daten[i:]
            return bytes(raus)
        laenge = struct.unpack(">H", daten[i + 2:i + 4])[0]
        if marker not in (0xE1, 0xED, 0xFE):
            raus += daten[i:i + 2 + laenge]
        i += 2 + laenge
    raise ValueError("JPEG ohne Bilddaten")


def png_bereinigen(daten: bytes) -> bytes:
    if daten[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("kein PNG")
    raus = bytearray(daten[:8])
    i = 8
    while i < len(daten):
        laenge = struct.unpack(">I", daten[i:i + 4])[0]
        typ = daten[i + 4:i + 8]
        if typ not in (b"tEXt", b"iTXt", b"zTXt", b"eXIf"):
            raus += daten[i:i + 12 + laenge]
        i += 12 + laenge
    return bytes(raus)


# ---- PDF ---------------------------------------------------------------------------------------
def _pdf_xmp_pakete(daten: bytes):
    yield from XMP_PAKET.findall(daten)
    for m in re.finditer(rb"stream\r?\n(.*?)\r?\nendstream", daten, re.S):
        roh = m.group(1)
        if roh[:1] == b"x":  # zlib-Kopf
            try:
                yield from XMP_PAKET.findall(zlib.decompress(roh))
            except zlib.error:
                pass


def pdf_befunde(pfad: Path) -> list[str]:
    from pypdf import PdfReader

    daten = pfad.read_bytes()
    befunde: list[str] = []
    info = PdfReader(io.BytesIO(daten)).metadata or {}
    if (b := _befund("PDF /Author", info.get("/Author", ""))):
        befunde.append(b)
    for paket in _pdf_xmp_pakete(daten):
        befunde += xmp_befunde(paket)
    return sorted(set(befunde))


def pdf_bereinigen(pfad: Path) -> None:
    from pypdf import PdfWriter
    from pypdf.generic import StreamObject

    writer = PdfWriter(clone_from=str(pfad))
    for obj in writer._objects:  # noqa: SLF001 - pypdf bietet keinen oeffentlichen Weg ueber alle Objekte
        if isinstance(obj, StreamObject) and obj.get("/Type") == "/Metadata":
            alt = obj.get_data()
            if xmp_befunde(alt):
                obj.set_data(xmp_leeren(alt))
    if writer.metadata and writer.metadata.get("/Author"):
        writer.add_metadata({"/Author": ""})
    puffer = io.BytesIO()
    writer.write(puffer)
    pfad.write_bytes(puffer.getvalue())


# ---- Einstieg ----------------------------------------------------------------------------------
def befunde(pfad: Path) -> list[str]:
    return pdf_befunde(pfad) if pfad.suffix.lower() == ".pdf" else bild_befunde(pfad)


def bereinigen(pfad: Path) -> None:
    endung = pfad.suffix.lower()
    if endung == ".pdf":
        pdf_bereinigen(pfad)
    elif endung in (".jpg", ".jpeg"):
        pfad.write_bytes(jpeg_bereinigen(pfad.read_bytes()))
    elif endung == ".png":
        pfad.write_bytes(png_bereinigen(pfad.read_bytes()))
    else:
        raise ValueError(f"{pfad.name}: Bereinigen nur fuer JPEG, PNG, PDF")
    if rest := befunde(pfad):
        raise RuntimeError(f"{pfad.name}: nach dem Bereinigen noch {rest}")


def ausgelieferte_dateien(root: Path = ROOT) -> list[Path]:
    """Was Jekyll ausliefert: keine Pfade mit Unterstrich- oder Punkt-Praefix."""
    return sorted(
        p for p in root.rglob("*")
        if p.suffix.lower() in ENDUNGEN
        and not any(t.startswith(("_", ".")) for t in p.relative_to(root).parts)
    )


def pruefen(root: Path = ROOT) -> list[tuple[str, str]]:
    ergebnis = []
    for pfad in ausgelieferte_dateien(root):
        rel = pfad.relative_to(root).as_posix()
        try:
            ergebnis += [(rel, b) for b in befunde(pfad)]
        except Exception as e:  # noqa: BLE001 - kaputte Datei ist auch ein Befund
            ergebnis.append((rel, f"nicht lesbar: {e}"))
    return ergebnis


def main(argv: list[str]) -> int:
    if len(argv) >= 2 and argv[0] == "bereinigen":
        for name in argv[1:]:
            bereinigen(Path(name))
            print(f"bereinigt: {name}")
        return 0
    if argv in ([], ["pruefen"]):
        treffer = pruefen()
        for rel, befund in treffer:
            print(f"  {rel}: {befund}")
        print(f"metadaten: {len(treffer)} Befunde")
        return 1 if treffer else 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
