"""Convert the manuscript to ADMET and DMPK reference style.

Two changes, both of which the journal requires and neither of which can be done
safely by a general regex:

1. In-text citations go from author and year to bracketed numbers placed before
   the punctuation. Every citation in the manuscript is listed explicitly below
   with the number of times it must occur; a count that does not match aborts the
   run, so a citation cannot be silently missed or doubled.
2. The reference list is rebuilt from results/admet_references.json in the
   journal's format, "[n] A.B. Surname, C.D. Surname. Title. Full Journal Title
   Vol (Year) first-last. https://doi.org/...", and renumbered in order of first
   appearance in the text, which is the order the journal specifies.

Nothing is written unless every replacement lands and no citation-shaped string
survives that is not on the KNOWN_NOT_CITATIONS list.

Usage: ./env/bin/python -I scripts/restyle_references.py
"""
import json
import re
import sys

PATH = "docs/manuscript.md"

# (literal as it reads in the text, replacement, how many times it must occur).
# Ordered longest-context first, so that a general form cannot consume a
# specific one: "(Tiwari et al. 2026a, 2026b)" must be taken before
# "(Tiwari et al. 2026a)", and "Hanser et al.'s (2016)" before
# "Hanser et al. (2016)".
REPLACEMENTS = [
    ("(Hoaglin & Welsch 1978; Rousseeuw & van Zomeren 1990)", "[40,41]", 1),
    ("(Kalliokoski et al. 2013; Landrum & Riniker 2024)", "[13,14]", 1),
    ("(Tiwari et al. 2026a, 2026b)", "[9,10]", 1),
    ("(Egan et al. 2018, 2019)", "[19,20]", 1),
    ("; Pajouhesh & Lenz 2005; Wager et al. 2010)", "; [16,15])", 1),
    ("; Pennington & Moustakas 2017)", "; [18])", 1),
    ("; Rogers & Hahn 2010)", "; [3])", 1),
    ("Zdrazil et al. 2023;", "[2];", 1),
    ("Hanser et al.'s (2016)", "Hanser et al.'s [38]", 1),
    ("(Tiwari et al. 2026a)", "[9]", 1),
    ("(Aniceto et al. 2016)", "[30]", 1),
    ("(Baell & Holloway 2010)", "[6]", 1),
    ("(Ballatore et al. 2013)", "[17]", 1),
    ("(Bemis & Murcko 1996)", "[4]", 1),
    ("(Brenk et al. 2008)", "[7]", 1),
    ("(Ertl & Schuffenhauer 2009)", "[5]", 1),
    ("(Gadaleta et al. 2016)", "[27]", 1),
    ("(Hanley & McNeil 1982)", "[8]", 1),
    ("(Hanser et al. 2016)", "[38]", 1),
    ("(Jia & Sosso 2026)", "[12]", 1),
    ("(Klingspohn et al. 2017)", "[32]", 1),
    ("(Meng et al. 2021)", "[1]", 2),
    ("(Netzeva et al. 2005)", "[24]", 1),
    ("(Norinder et al. 2014)", "[37]", 2),
    ("(OECD 2007)", "[23]", 2),
    ("(Pedregosa et al. 2011)", "[21]", 1),
    ("(Prabhakar et al. 2026)", "[11]", 3),
    ("(Sahigara et al. 2013)", "[29]", 1),
    ("(Toplak et al. 2014)", "[36]", 1),
    ("(Tropsha 2010)", "[26]", 1),
    ("Hanser et al. (2016)", "Hanser et al. [38]", 2),
    ("Jaworska et al. (2005)", "Jaworska et al. [25]", 1),
    ("Klingspohn et al. (2017)", "Klingspohn et al. [32]", 4),
    ("Mathea et al. (2016)", "Mathea et al. [31]", 2),
    ("Mora et al. (2024)", "Mora et al. [39]", 1),
    ("Rakhimbekova et al. (2020)", "Rakhimbekova et al. [33]", 1),
    ("Sahigara et al. (2012)", "Sahigara et al. [28]", 2),
    ("Sheridan et al. (2004)", "Sheridan et al. [34]", 1),
    ("Sheridan (2012)", "Sheridan [35]", 2),
    # RDKit is named in prose rather than cited parenthetically, so its entry
    # would otherwise be the one reference with no bracket anywhere in the text.
    ("computed with RDKit;", "computed with RDKit [22];", 1),
]

# Parenthesised strings that contain a four-digit year but are not citations.
KNOWN_NOT_CITATIONS = [
    "(2026-11-16", "(2026-11-19)", "(2026-11-21)",
]

# The three references Crossref cannot supply, written out by hand.
BY_HAND = {
    21: "F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, "
        "M. Blondel, P. Prettenhofer, R. Weiss, V. Dubourg, J. Vanderplas, A. Passos, "
        "D. Cournapeau, M. Brucher, M. Perrot, E. Duchesnay. Scikit-learn: machine "
        "learning in Python. Journal of Machine Learning Research 12 (2011) 2825-2830.",
    22: "RDKit: open-source cheminformatics. https://www.rdkit.org",
    23: "OECD. Guidance Document on the Validation of (Quantitative) Structure-Activity "
        "Relationship [(Q)SAR] Models. OECD Series on Testing and Assessment No. 69, "
        "OECD Publishing, Paris, France, 2007. https://doi.org/10.1787/9789264085442-en",
}


def flexible(lit):
    """Match the literal across the line wrapping in the source."""
    return re.compile(r"\s+".join(re.escape(p) for p in lit.split()))


def main():
    src = open(PATH, encoding="utf-8").read()
    body, reflist = src.split("\n## References\n", 1)

    # ---------------------------------------------------- in-text citations
    for lit, repl, want_n in REPLACEMENTS:
        pat = flexible(lit)
        got = len(pat.findall(body))
        if got != want_n:
            sys.exit(f"ABORT: {lit!r} occurs {got} times, expected {want_n}")
        body = pat.sub(repl.replace("\\", "\\\\"), body)
    print(f"{sum(n for _, _, n in REPLACEMENTS)} in-text citations converted")

    flat = re.sub(r"\s+", " ", body)
    # A parenthetical that already carries a bracketed number has been converted;
    # what is left inside it is prose that happens to contain four digits, such as
    # a date or a fingerprint bit count.
    leftovers = [m.group(0) for m in
                 re.finditer(r"\([^()]*?\b(?:19|20)\d{2}[a-z]?\b[^()]*?\)", flat)
                 if not re.search(r"\[\d", m.group(0))
                 and not any(m.group(0).startswith(k) for k in KNOWN_NOT_CITATIONS)]
    if leftovers:
        sys.exit("ABORT: citation-shaped strings survive conversion:\n  " +
                 "\n  ".join(sorted(set(leftovers))))
    print("no unconverted citation-shaped strings remain")

    # ------------------------------------------- renumber by first appearance
    order, seen = [], set()
    for m in re.finditer(r"\[(\d+(?:,\d+)*)\]", body):
        for part in m.group(1).split(","):
            n = int(part)
            if n not in seen:
                seen.add(n)
                order.append(n)
    recs = {r["n"]: r for r in
            json.load(open("results/admet_references.json"))["records"]}
    missing = [n for n in recs if n not in seen]
    if missing:
        sys.exit(f"ABORT: references never cited after conversion: {missing}")
    renum = {old: i + 1 for i, old in enumerate(order)}
    print(f"renumbered {len(order)} references in order of first appearance")

    body = re.sub(r"\[(\d+(?:,\d+)*)\]",
                  lambda m: "[" + ",".join(str(renum[int(p)])
                                           for p in m.group(1).split(",")) + "]",
                  body)

    # ------------------------------------------------------- reference list
    lines = []
    for old in order:
        new = renum[old]
        if old in BY_HAND:
            lines.append(f"[{new}] {BY_HAND[old]}")
            continue
        r = recs[old]
        authors = ", ".join(r["authors"])
        pages = r.get("page") or r.get("article_number") or ""
        where = f"{r['journal']} {r['volume'] or ''} ({r['year']})"
        where = re.sub(r"\s+", " ", where).strip()
        if pages:
            where += f" {pages}"
        title = r["title"].rstrip(".")
        lines.append(f"[{new}] {authors}. {title}. {where}. "
                     f"https://doi.org/{r['doi']}")

    out = body + "\n## References\n\n" + "\n".join(lines) + "\n"
    open(PATH, "w", encoding="utf-8").write(out)
    print(f"wrote {len(lines)} reference lines in the journal's style")


if __name__ == "__main__":
    main()
