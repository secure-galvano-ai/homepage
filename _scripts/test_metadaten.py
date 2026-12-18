"""Tests fuer metadaten.py und die Oeffentlich-Pruefung in check_site.py (seit 18.12.2026).

    py -m pytest _scripts/test_metadaten.py -q
"""

from __future__ import annotations

import io
import sys
from pathlib import Path

import pytest
from PIL import Image, ImageChops

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_site  # noqa: E402
import metadaten  # noqa: E402

NAME = "Erika Musterfrau Fotografie"  # synthetisch
XMP = (f'<x:xmpmeta xmlns:x="adobe:ns:meta/">'
       f'<rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
       f'<rdf:Description xmlns:dc="http://purl.org/dc/elements/1.1/"'
       f' xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/">'
       f"<dc:creator><rdf:Seq><rdf:li>{NAME}</rdf:li></rdf:Seq></dc:creator>"
       f"<photoshop:Credit>{NAME}</photoshop:Credit>"
       f"</rdf:Description></rdf:RDF></x:xmpmeta>")


def _jpeg(pfad: Path) -> None:
    im = Image.new("RGB", (32, 24), (40, 90, 160))
    exif = Image.Exif()
    exif[315] = NAME
    im.save(pfad, "JPEG", quality=90, exif=exif, xmp=XMP.encode())


def _pdf(pfad: Path, autor: str = NAME) -> None:
    from pypdf import PdfWriter
    from pypdf.generic import DecodedStreamObject, NameObject

    w = PdfWriter()
    w.add_blank_page(200, 200)
    w.add_metadata({"/Author": autor, "/Title": "Muster"})
    meta = DecodedStreamObject()
    meta.set_data(XMP.encode())
    meta[NameObject("/Type")] = NameObject("/Metadata")
    meta[NameObject("/Subtype")] = NameObject("/XML")
    w._root_object[NameObject("/Metadata")] = w._add_object(meta)  # noqa: SLF001
    w.write(pfad)


def test_jpeg_befund_und_verlustfrei_bereinigt(tmp_path):
    pfad = tmp_path / "foto.jpg"
    _jpeg(pfad)
    befunde = metadaten.befunde(pfad)
    assert any("EXIF Artist" in b for b in befunde)
    assert any("XMP dc:creator" in b for b in befunde)
    vorher = Image.open(io.BytesIO(pfad.read_bytes())).convert("RGB")

    metadaten.bereinigen(pfad)

    assert metadaten.befunde(pfad) == []
    nachher = Image.open(pfad).convert("RGB")
    assert ImageChops.difference(vorher, nachher).getbbox() is None


def test_png_textfeld_wird_gefunden_und_entfernt(tmp_path):
    from PIL.PngImagePlugin import PngInfo

    pfad = tmp_path / "logo.png"
    info = PngInfo()
    info.add_text("Author", NAME)
    Image.new("RGB", (8, 8)).save(pfad, pnginfo=info)
    assert metadaten.befunde(pfad) == [f"PNG Author: {NAME}"]
    metadaten.bereinigen(pfad)
    assert metadaten.befunde(pfad) == []


def test_pdf_xmp_und_author_werden_geleert(tmp_path):
    pfad = tmp_path / "artikel.pdf"
    _pdf(pfad)
    befunde = metadaten.befunde(pfad)
    assert f"PDF /Author: {NAME}" in befunde
    assert f"XMP dc:creator: {NAME}" in befunde

    metadaten.bereinigen(pfad)

    assert metadaten.befunde(pfad) == []
    from pypdf import PdfReader
    r = PdfReader(pfad)
    assert r.metadata is not None
    assert len(r.pages) == 1 and r.metadata.get("/Title") == "Muster"
    xmp = r.xmp_metadata
    assert xmp is not None and not any(xmp.dc_creator)  # Struktur bleibt, Name ist weg


def test_eigene_angaben_sind_erlaubt(tmp_path):
    pfad = tmp_path / "eigen.pdf"
    _pdf(pfad, autor="Stefan Maier")
    assert not any("/Author" in b for b in metadaten.befunde(pfad))


def test_pruefen_sieht_nur_ausgelieferte_dateien(tmp_path):
    (tmp_path / "assets").mkdir()
    (tmp_path / "_quelle").mkdir()
    _jpeg(tmp_path / "assets" / "a.jpg")
    _jpeg(tmp_path / "_quelle" / "b.jpg")
    treffer = metadaten.pruefen(tmp_path)
    assert {rel for rel, _ in treffer} == {"assets/a.jpg"}


@pytest.fixture
def leere_fehler(monkeypatch, tmp_path):
    monkeypatch.setattr(check_site, "ROOT", tmp_path)
    monkeypatch.setattr(check_site, "errors", [])
    return tmp_path


# Die Beispiele sind zerteilt, damit diese Datei selbst die Pruefung nicht ausloest.
@pytest.mark.parametrize("zeile", [
    'PDF = ROOT / "Business Development"' + ' / "resources" / "cv.pdf"',  # Form des Anlasses
    "Quelle: Business Development" + "/resources/credentials/cv.pdf",
    "C:" + "/Users/jemand/Desktop/x.txt",
    "C:" + "\\Users\\jemand\\x.txt",
    "siehe BD" + "/areas/compliance/working/notiz.md",
    "os.path.join('BD'" + ", 'instanz', 'x.yaml')",
    "Firma - Dokumente" + "/03_Marke/bild.jpg",
])
def test_check_oeffentlich_meldet_interne_pfade(leere_fehler, zeile):
    (leere_fehler / "_skript.py").write_text(zeile + "\n", encoding="utf-8")
    check_site.check_oeffentlich()
    assert len(check_site.errors) == 1 and "interner Pfad" in check_site.errors[0], check_site.errors


def test_check_oeffentlich_laesst_erlaubte_verweise(leere_fehler):
    (leere_fehler / "base.css").write_text(
        "/* Business Development/areas/brand/corporate_design.md, BD/areas/homepage/ */\n"
        "Strategie & Business Development, BD-Team, Business Development / Vertrieb\n",
        encoding="utf-8")
    check_site.check_oeffentlich()
    assert check_site.errors == []


def test_check_metadaten_meldet_als_fehler(leere_fehler):
    (leere_fehler / "docs").mkdir()
    _pdf(leere_fehler / "docs" / "x.pdf")
    check_site.check_metadaten()
    assert any("docs/x.pdf" in e and "bereinigen" in e for e in check_site.errors)
