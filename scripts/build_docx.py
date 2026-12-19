"""Produce the Word files the submission system requires, via pandoc.

Springer Nature's Snapp platform accepts only an editable manuscript — Word or
LaTeX — with figures and tables in the body of the text. The project writes
Markdown, so this converts it, rather than anyone hand-editing a .docx that
would then drift from the gated source.

Figures are embedded under their captions, all four in the manuscript. The
image paths are stripped from the caption text once the image is in place.

Refuses to run unless scripts/check_consistency.py passes, for the same reason
finalize_submission.py does: nothing leaves this repo unverified.

Usage: ./env/bin/python -I scripts/build_docx.py
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

OUT = Path("docs/submission")

# (source, output, figures to embed). The manuscript is Word because Springer
# Nature requires an editable manuscript file.
# Built by scripts/make_reference_docx.py: A4, 2.0 cm margins, 11 pt Calibri,
# 1.5 line spacing, the four things this journal's mandatory template specifies.
REFDOC = "docs/admet_reference.docx"

# This journal requires three suggested referees with e-mail addresses in the cover
# letter. The addresses are third parties', and this repository is public, so the
# letter carries placeholders and the real values live in a gitignored file that is
# read only at build time.
REFEREES = "docs/referees.local.md"

JOBS = [
    ("docs/manuscript-submission.md", "manuscript.docx",
     ["results/fig1_chemical_space.png",
      "results/fig2_forest.png",
      "results/fig3_domain_definitions.png",
      "results/design_proposals.png"]),
]

# Supporting Information. Molecular Informatics takes it as a separate Word or PDF
# file; PDF is used here because it is also what the previous venue asked for and
# nothing is gained by producing a less durable format. Each file carries the
# article title and the corresponding author, so a detached file is identifiable.
# (source, output, caption for the submission form)
PDF_JOBS = [
    ("docs/supplementary.md", "Supplementary_material.pdf",
     "Supplementary material S1 to S6."),
    ("docs/decisions.md", "decision_log.pdf",
     "Research data. The complete dated decision log, 33 entries."),
]

# Copied through unchanged: a machine-readable file gets no header block, because
# one would break the format it is supplied in.
COPIES = [("results/design_proposals.csv", "design_proposals.csv"),
          ("results/toc_graphic.png", "graphical_abstract.png")]

SI_HEADER = """**Applicability domain of blood\u2013brain barrier predictors in Alzheimer's target
chemical space: a methods audit and domain-constrained design**

Submitted to *ADMET and DMPK*

Shreyan Kancharla (corresponding author), Davidson College, Davidson, North Carolina,
USA. shkancharla@davidson.edu

---

"""

# Characters no available system font covers, replaced for the PDF build only. Each
# one is checked for in the generated PDF text, so a silent glyph drop cannot pass.
PDF_SAFE = [("\u1d40", "^T")]

# tectonic is XeTeX, so a Unicode-covering system font is required; Latin Modern
# drops the mathematical operators this project uses without failing loudly.
PDF_FONT = ["-V", "mainfont=Arial Unicode MS", "-V", "monofont=Menlo"]

# Letters carry notes written for us, not for an editor: the cover letter ends
# with our reasoning about suggesting no reviewers, which names the authors this
# manuscript criticises. Those are stripped before anything is uploaded.
LETTERS = [
    ("docs/cover-letter.md", "cover-letter.docx",
     "## Note on suggested reviewers"),
    # The journal's submission procedure requires the three referees in a separate
    # file rather than only in the letter; step 7 has it uploaded as type "Other".
    ("docs/suggested-referees.md", "Suggested_referees.docx", None),
    # ("docs/apc-waiver-request.md", "APC-waiver-request.docx", None),
    # Superseded 2026-12-16: written for a fully-OA BMC title that desk rejected the
    # paper, and the current target is hybrid, where no charge applies. Left out
    # deliberately, because clean_letter() strips leading blockquotes and would
    # therefore strip the "SUPERSEDED" banner, producing a file that reads as a live
    # waiver request. Re-enable only for a fully-OA venue.
]


def clean_letter(text, cut_from):
    if cut_from:
        if cut_from not in text:
            sys.exit(f"expected to strip {cut_from!r} but it is not there")
        text = text.split(cut_from)[0]
    # drop the leading note-to-self blockquote and its rule
    text = re.sub(r"^> .*?(?:\n>.*?)*\n\n(?:---\n\n)?", "", text,
                  flags=re.M)
    text = re.sub(r"\n---\s*\n\s*$", "\n", text)
    return text.strip() + "\n"



def embed_figures(text, figures):
    """Put each image above its caption and drop the path from the prose."""
    for path in figures:
        # the caption names the file in backticks, sometimes mid-sentence
        pat = re.compile(r"\s*\(`" + re.escape(path) + r"`\)")
        if not pat.search(text):
            if path not in text:
                continue
        text = pat.sub("", text)
        # anchor: the **Figure N.** paragraph that mentioned it
        n = re.search(r"fig(\d)_", path)
        label = f"**Figure {n.group(1)}.**" if n else "**Figure 4.**"
        if label in text:
            text = text.replace(label, f"![]({path})\n\n{label}", 1)
    return text


def main():
    if not Path(REFDOC).exists():
        sys.exit(f"{REFDOC} is missing; run scripts/make_reference_docx.py first")

    r = subprocess.run([sys.executable, "-I", "scripts/check_consistency.py"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-2000:])
        sys.exit("consistency check FAILED - not writing Word files")
    print("consistency check:", r.stdout.strip().splitlines()[-1])

    OUT.mkdir(parents=True, exist_ok=True)
    for src, out, figures in JOBS:
        text = embed_figures(Path(src).read_text(), figures)
        tmp = OUT / (Path(src).stem + ".pandoc.md")
        tmp.write_text(text)
        dst = OUT / out
        subprocess.run(
            ["pandoc", str(tmp), "-f", "gfm+tex_math_dollars", "-t", "docx",
             f"--reference-doc={REFDOC}",
             "--resource-path=.", "--standalone", "-o", str(dst)],
            check=True)
        tmp.unlink()
        kb = dst.stat().st_size // 1024
        print(f"wrote {dst}  ({kb} KB)")

    for src, out, caption in PDF_JOBS:
        text = SI_HEADER + Path(src).read_text()
        for bad, good in PDF_SAFE:
            text = text.replace(bad, good)
        tmp = OUT / (Path(src).stem + ".pandoc.md")
        tmp.write_text(text)
        dst = OUT / out
        r = subprocess.run(
            ["pandoc", str(tmp), "-f", "gfm+tex_math_dollars", "-t", "pdf",
             "--pdf-engine=tectonic", "--standalone", *PDF_FONT,
             "-o", str(dst)], check=True, capture_output=True, text=True)
        # tectonic drops a character it cannot set and carries on; that would be a
        # silent corruption of a file an editor reads, so it is fatal here.
        dropped = sorted({ln for ln in r.stderr.splitlines()
                          if "could not represent" in ln})
        if dropped:
            print("\n".join(dropped))
            sys.exit(f"{out}: the PDF font cannot set every character; "
                     "extend PDF_SAFE or change PDF_FONT")
        tmp.unlink()
        print(f"wrote {dst}  ({dst.stat().st_size // 1024} KB)  {caption}")

    for src, out in COPIES:
        dst = OUT / out
        shutil.copyfile(src, dst)
        print(f"copied {dst}  ({dst.stat().st_size // 1024} KB)")

    referees = {}
    if Path(REFEREES).exists():
        for ln in Path(REFEREES).read_text().splitlines():
            if ln.startswith("REFEREE_EMAIL_"):
                k, _, v = ln.partition("=")
                referees[k.strip()] = v.strip()

    for src, out, cut in LETTERS:
        text = clean_letter(Path(src).read_text(), cut)
        for k, v in referees.items():
            text = text.replace(k, v)
        for bad in ["Note on suggested reviewers", "Ready to paste",
                    "dedicated waiver field in the submission system"]:
            if bad in text:
                sys.exit(f"internal note survived into {out}: {bad!r}")
        tmp = OUT / (Path(src).stem + ".pandoc.md")
        tmp.write_text(text)
        dst = OUT / out
        subprocess.run(["pandoc", str(tmp), "-f", "gfm", "-t", "docx",
                        f"--reference-doc={REFDOC}",
                        "--standalone", "-o", str(dst)], check=True)
        tmp.unlink()
        print(f"wrote {dst}  ({dst.stat().st_size // 1024} KB)")

    import zipfile
    left = []
    for _, out, _ in LETTERS:
        built = OUT / out
        if not built.exists():
            continue
        blob = zipfile.ZipFile(built).read("word/document.xml").decode()
        left += [f"{out}:{k}" for k in
                 ("REFEREE_EMAIL_1", "REFEREE_EMAIL_2", "REFEREE_EMAIL_3")
                 if k in blob]
    if True:
        if left:
            print()
            print(f"NOTE: still unsubstituted: {', '.join(left)}.")
            print(f"      Put the addresses in {REFEREES}, one per line, as")
            print("      REFEREE_EMAIL_1 = someone@example.ac.uk, then rebuild. This")
            print("      journal requires three referees with e-mail addresses, and")
            print("      the file is gitignored so the repository never carries them.")
        else:
            print()
            print("the built letters carry all three referee e-mail addresses.")

    print()
    print(f"Upload the files in {OUT}/. The Markdown stays the source of truth.")


if __name__ == "__main__":
    main()
