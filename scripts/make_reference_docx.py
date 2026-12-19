"""Build the Word reference document that gives the manuscript the journal's layout.

ADMET and DMPK makes the use of its Word template mandatory and charges a
1,500 EUR administrative fee for a submission that does not comply. Its template
ships as a legacy .doc; macOS textutil converts that to .docx only by discarding
the style definitions and resetting the page to US Letter in Times, so the
converted file is useless as a pandoc reference document.

This builds one instead, from pandoc's own default, patched to the four things
the journal states in words: A4 paper, 2.0 cm margins, 11 point Calibri, and
1.5 line spacing. The result is checked after writing, so a silent failure to
patch cannot pass.

Usage: ./env/bin/python -I scripts/make_reference_docx.py
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

OUT = Path("docs/admet_reference.docx")

# twips: 1 cm = 567, 1 pt = 20. Half-points for font size.
A4_W, A4_H = 11906, 16838
MARGIN = 1134          # 2.0 cm
FONT = "Calibri"
SIZE_HALF_PT = 22      # 11 pt
LINE = 360             # 1.5 line spacing at 240 twips per line


def main():
    tmp = Path(tempfile.mkdtemp())
    base = tmp / "base.docx"
    with open(base, "wb") as fh:
        r = subprocess.run(["pandoc", "--print-default-data-file", "reference.docx"],
                           stdout=fh, check=True)

    work = tmp / "x"
    with zipfile.ZipFile(base) as z:
        z.extractall(work)

    # ---- page size and margins. pandoc's default sectPr carries neither, so
    # they are inserted rather than substituted.
    doc = work / "word" / "document.xml"
    d = doc.read_text(encoding="utf-8")
    if "<w:pgSz" in d:
        sys.exit("ABORT: pandoc's default now sets a page size; revisit this script")
    inserted = (f'<w:sectPr><w:pgSz w:w="{A4_W}" w:h="{A4_H}" />'
                f'<w:pgMar w:top="{MARGIN}" w:right="{MARGIN}" w:bottom="{MARGIN}" '
                f'w:left="{MARGIN}" w:header="708" w:footer="708" w:gutter="0" />')
    if d.count("<w:sectPr>") != 1:
        sys.exit(f"ABORT: {d.count('<w:sectPr>')} sectPr elements, expected 1")
    d = d.replace("<w:sectPr>", inserted, 1)
    doc.write_text(d, encoding="utf-8")

    # ---- default font, size and line spacing, set on docDefaults so that every
    # style inherits them.
    st = work / "word" / "styles.xml"
    t = st.read_text(encoding="utf-8")
    subs = [
        ('<w:rFonts w:asciiTheme="minorHAnsi" w:eastAsiaTheme="minorEastAsia" '
         'w:hAnsiTheme="minorHAnsi" w:cstheme="minorBidi" />',
         f'<w:rFonts w:ascii="{FONT}" w:hAnsi="{FONT}" w:eastAsia="{FONT}" '
         f'w:cs="{FONT}" />'),
        ('<w:sz w:val="24" />', f'<w:sz w:val="{SIZE_HALF_PT}" />'),
        ('<w:szCs w:val="24" />', f'<w:szCs w:val="{SIZE_HALF_PT}" />'),
        ('<w:spacing w:after="200" />',
         f'<w:spacing w:after="120" w:line="{LINE}" w:lineRule="auto" />'),
    ]
    for old, repl in subs:
        if t.count(old) < 1:
            sys.exit(f"ABORT: styles.xml has no {old[:40]}...; revisit this script")
        t = t.replace(old, repl, 1)
    st.write_text(t, encoding="utf-8")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    if OUT.exists():
        OUT.unlink()
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(work.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(work).as_posix())

    # ---- verify what was actually written
    with zipfile.ZipFile(OUT) as z:
        d = z.read("word/document.xml").decode()
        y = z.read("word/styles.xml").decode()
    checks = {
        "A4 page size": f'w:w="{A4_W}"' in d,
        "2.0 cm margins": f'w:top="{MARGIN}"' in d,
        f"{FONT} default font": f'w:ascii="{FONT}"' in y,
        "11 pt default size": f'<w:sz w:val="{SIZE_HALF_PT}" />' in y,
        "1.5 line spacing": f'w:line="{LINE}"' in y,
    }
    for k, v in checks.items():
        print(f"  {'ok ' if v else 'NO '} {k}")
    shutil.rmtree(tmp, ignore_errors=True)
    if not all(checks.values()):
        sys.exit("ABORT: the written file does not carry every setting")
    print(f"wrote {OUT}  ({OUT.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
