"""Pre-submission check: do the documents agree with the recorded results?

Every claim below is a number that appears in the manuscript, the supplementary
information or the cover letter, checked against the file that produced it. A
mismatch means a document drifted from its analysis, which is the failure mode
this project has been guarding against throughout.

Exit status is non-zero if anything fails, so this can gate a submission.

Usage: ./env/bin/python -I scripts/check_consistency.py
"""
import csv
import json
import re
import sys

DOCS = {
    "manuscript": "docs/manuscript.md",
    "supplementary": "docs/supplementary.md",
    "cover letter": "docs/cover-letter.md",
}
text = {k: open(v).read() for k, v in DOCS.items()}

real = json.load(open("results/confirmatory_real.json"))
nov = json.load(open("results/novelty.json"))
defs = json.load(open("results/secondary_domain_defs.json"))["definitions"]
enum_txt = open("results/design_enumeration.txt").read()
topo_txt = open("results/design_enumeration_topology.txt").read()
with open("results/design_proposals.csv") as fh:
    rows = list(csv.DictReader(fh))

checks, failures = [], []


def want(label, value, docs, pattern=None):
    """Assert `value` appears in each named document.

    Prose writes four-figure numbers with a thousands separator while the
    verbatim result blocks do not, so a bare integer matches either form.
    """
    if pattern:
        pat = pattern
    elif isinstance(value, int) and value >= 1000:
        d = str(value)
        pat = re.escape(d[:-3]) + ",?" + re.escape(d[-3:])
    elif isinstance(value, (int, float)):
        # Bare substring matching gave false passes: "34" matched inside
        # "345.3", so a drifted decision-log count passed the gate. A number
        # must not be flanked by more digits, or by a separator that makes it
        # part of a longer number. Trailing prose punctuation still matches.
        pat = (r"(?<!\d)(?<![\d][.,])" + re.escape(str(value))
               + r"(?!\d)(?![.,]\d)")
    else:
        pat = re.escape(str(value))
    for d in docs:
        ok = re.search(pat, text[d]) is not None
        checks.append((ok, f"{label} = {value}", d))
        if not ok:
            failures.append(f"{label} ({value}) not found in {d}")


def same(label, a, b):
    ok = a == b
    checks.append((ok, f"{label}: {a} == {b}", "results"))
    if not ok:
        failures.append(f"{label}: {a} != {b}")


# ---------------------------------------------------- internal consistency
f3 = int(re.search(r"F3 predicted BBB\+.*?:\s*(\d+)", enum_txt).group(1))
f3_topo = int(re.search(r"F3 predicted BBB\+.*?:\s*(\d+)", topo_txt).group(1))
same("novel + known == F3 survivors", nov["n_novel"] + nov["n_known"], f3)
same("CSV rows == novel count", len(rows), nov["n_novel"])
same("topology gain == 86", f3_topo - f3, 86)
same("primary n == proximal n", real["proximal"]["n"], 492)

prop = real["results"]["property"]
same("delta rounds to 0.028", round(prop["delta"], 3), 0.028)
same("CI is the recorded one",
     (round(prop["lo"], 4), round(prop["hi"], 4)), (-0.0164, 0.0749))

brenk20 = sum(1 for r in rows[:20] if r["brenk_alert"])
same("BRENK in top 20 == 7", brenk20, 7)
same("scaffolds in top 20 == 20",
     len({r["scaffold"] for r in rows[:20]}), 20)
same("parents in top 20 == 20",
     len({r["parent_chembl"] for r in rows[:20]}), 20)

tan = [float(r["max_tanimoto"]) for r in rows[:20]]
same("top-20 Tanimoto range", (min(tan), max(tan)), (0.351, 0.483))

# ------------------------------------------------- documents vs the results
want("curated AChE actives", 2391, ["manuscript", "supplementary"])
want("B3DB reference", 3892, ["manuscript", "supplementary"])
want("proximal holdout n", 492, ["manuscript", "supplementary"])
want("F3 survivors", f3, ["manuscript", "supplementary"])
want("novel survivors", nov["n_novel"], ["manuscript", "supplementary"])
want("primary delta", "0.028", ["manuscript", "cover letter"])
want("F6 cost", 86, ["manuscript", "supplementary"])

# numbers that live only in prose and so can drift unnoticed
f6_blocked = int(re.search(r"F6 scaffold retained\s*:\s*(\d+)",
                           topo_txt).group(1)) - \
    int(re.search(r"F6 scaffold retained\s*:\s*(\d+)", enum_txt).group(1))
same("F6 blocks 1516 ring-altering products", f6_blocked, 1516)
want("F6 blocked products", f6_blocked, ["manuscript"])

power = open("results/power.txt").read()
bace_n, bace_mde = re.search(
    r"BACE1 at 0\.35 \(n=\s*(\d+)\): SE [\d.]+\s+MDE dAUC ~ ([\d.]+)",
    power).groups()
want("BACE1 n", int(bace_n), ["manuscript"])
want("BACE1 MDE", bace_mde, ["manuscript"])
want("parents", len({r["parent_chembl"] for r in rows}), ["manuscript",
                                                          "supplementary"])
want("scaffolds", len({r["scaffold"] for r in rows}), ["manuscript"])
want("BRENK flagged", 200, ["manuscript", "supplementary"])
want("registration DOI", "10.17605/OSF.IO/UQR62",
     ["manuscript", "supplementary", "cover letter"])
want("ORCID (S.K.)", "0009-0009-8654-110X", ["cover letter", "manuscript"])
want("Jaccard C/D identical", "1.000", ["supplementary", "manuscript"],
     pattern=r"1\.000")

# §3.5 claims the C/D identity is algebraic (h = 1/n + D^2/(n-1)), so the two
# definitions must select the *same* proximal compounds; anything else is a bug in
# the domain-definition code, and §3.5 now reports this as a positive control.
same("C and D select one proximal set",
     defs["C mahalanobis"]["prox"], defs["D leverage"]["prox"])

# §3.3 and §4.1 read the bounded primary effect against Klingspohn et al. (2017),
# which puts the largest benefit of a classification applicability domain at
# AUC ROC 0.7-0.9. That argument holds only while every arm sits in the band.
arm_aucs = {
    "proximal": real["proximal"]["auc"],
    "property-matched control": real["results"]["property"]["control_auc"],
    "random control": real["results"]["random"]["control_auc"],
}
same("all three arms inside the 0.7-0.9 band",
     all(0.7 <= v <= 0.9 for v in arm_aucs.values()), True)
for label, v in arm_aucs.items():
    want(f"{label} AUC", f"{v:.4f}", ["manuscript"])
want("scaffold Jaccard", "0.010", ["manuscript"], pattern=r"0\.010")

# F7 property window: quoted in §3.9 prose, defined only in the enumeration code
win = re.search(r"F7 property window\s+MW <= (\d+), cLogP (\d+)-(\d+), "
                r"TPSA <= (\d+)", open("scripts/design_enumerate.py").read())
mw, lo, hi, tpsa = win.groups()
want("F7 property window", f"MW ≤ {mw}, cLogP {lo}–{hi}, TPSA ≤ {tpsa}",
     ["manuscript"])

# decision-log entry count: quoted in prose, and it had drifted (24 -> 27)
n_entries = len(re.findall(r"^## (\d{4}-\d{2}-\d{2}) \u2014 ",
                           open("docs/decisions.md").read(), re.M))
want("decision-log entries", n_entries, ["supplementary"],
     pattern=rf"{n_entries} dated entries")

# every listed reference must be cited in the body: an uncited reference is a
# desk-reject-grade defect, and ten of them survived to the final read-through
body, reflist = text["manuscript"].split("## References", 1)
cited = body + text["supplementary"]
nums = re.findall(r"^\[(\d+)\] ", reflist, flags=re.M)
cited_nums = set()
for m in re.finditer(r"\[(\d+(?:,\d+)*)\]", body):
    cited_nums.update(m.group(1).split(","))
for num in nums:
    ok = num in cited_nums
    checks.append((ok, f"reference [{num}] is cited in text", "manuscript"))
    if not ok:
        failures.append(f"reference [{num}] is never cited in text")

ok = [int(n) for n in nums] == list(range(1, len(nums) + 1))
checks.append((ok, f"{len(nums)} references numbered contiguously from 1",
               "manuscript"))
if not ok:
    failures.append("the reference list is not numbered contiguously from 1")

# the journal numbers references in order of first appearance, so the first
# bracket in the body must be [1] and no number may appear before its predecessor
first_use, seq = {}, []
for m in re.finditer(r"\[(\d+(?:,\d+)*)\]", body):
    for part in m.group(1).split(","):
        if part not in first_use:
            first_use[part] = len(first_use)
            seq.append(int(part))
ok = seq == sorted(seq)
checks.append((ok, "references first appear in numerical order", "manuscript"))
if not ok:
    bad = next(b for a, b in zip(seq, seq[1:]) if b < a)
    failures.append(f"reference [{bad}] first appears out of order; this journal "
                    "numbers references by order of first appearance")

# ----------------------------------------------------- ADMET and DMPK rules
# This journal charges a 1,500 EUR administrative fee for submissions that do not
# comply with its author guidelines, so each stated rule is asserted rather than
# trusted: a structured abstract of at most 250 words under four named
# sub-headings, at most six semicolon-separated keywords none of which appears in
# the title, and a running title of at most five words. Read from the journal's
# guidelines on 2026-12-19. A venue change means changing this block and nothing else.
title_line = text["manuscript"].split("\n", 1)[0]
abstract = text["manuscript"].split("## Abstract", 1)[1].split("**Keywords:**")[0]
plain = re.sub(r"\*\*|\*|`", "", abstract)
n_words = len(plain.split())
ok = n_words <= 250
checks.append((ok, f"abstract {n_words} words (<=250)", "manuscript"))
if not ok:
    failures.append(f"abstract is {n_words} words, over the journal's 250 limit")

for head in ("Background and purpose", "Experimental approach", "Key results",
             "Conclusion"):
    ok = f"**{head}:**" in abstract
    checks.append((ok, f"abstract sub-heading: {head}", "manuscript"))
    if not ok:
        failures.append(f"structured abstract is missing the {head} sub-heading")

kw_block = text["manuscript"].split("**Keywords:**", 1)[1].split("\n\n")[0]
kws = [k.strip() for k in kw_block.replace("\n", " ").split(";") if k.strip()]
ok = 1 <= len(kws) <= 6
checks.append((ok, f"{len(kws)} keywords (max 6)", "manuscript"))
if not ok:
    failures.append(f"{len(kws)} keywords, over the journal's six")

# the journal's template says "One paragraph only", and a published paper in it
# runs the four sub-headings inline rather than as separate paragraphs
ok = "\n\n" not in abstract.strip()
checks.append((ok, "abstract is a single paragraph", "manuscript"))
if not ok:
    failures.append("the abstract is split into paragraphs; this journal's template "
                    "says one paragraph only")

title_words = set(re.findall(r"[a-z]+", title_line.lower()))
clash = sorted({w for k in kws for w in re.findall(r"[a-z]+", k.lower())
                if w in title_words})
ok = not clash
checks.append((ok, "no keyword word reused from the title", "manuscript"))
if not ok:
    failures.append(f"keywords reuse words from the title, which this journal forbids: {clash}")

run = text["manuscript"].split("**Running title:**", 1)
ok = len(run) == 2
checks.append((ok, "running title present", "manuscript"))
if not ok:
    failures.append("no running title, which this journal requires")
else:
    rt = run[1].split("\n\n")[0].strip()
    ok = len(rt.split()) <= 5
    checks.append((ok, f"running title {len(rt.split())} words (<=5)", "manuscript"))
    if not ok:
        failures.append(f"running title is {len(rt.split())} words, over the five allowed")

for d in ("manuscript", "supplementary", "cover letter"):
    for stale in ("Additional file", "Online Resource", "Supporting Information"):
        ok = stale not in text[d]
        checks.append((ok, f"no leftover {stale} reference", d))
        if not ok:
            failures.append(f"{d} still says {stale}; this journal says Supplementary material")

for head in ["Ethics approval and consent to participate",
             "Consent for publication", "Data and code availability",
             "Competing interests", "Funding", "Authors' contributions",
             "Acknowledgements"]:
    ok = f"### {head}" in text["manuscript"]
    checks.append((ok, f"declaration: {head}", "manuscript"))
    if not ok:
        failures.append(f"missing required declaration section: {head}")

# ------------------------------------------------------- hygiene / leftovers
for name, body in text.items():
    for pat, why in [(r"\[AUTHORS(?!: suggested reviewers)",
                      "unresolved [AUTHORS] marker"),
                     (r"\bTODO\b", "TODO left in text"),
                     (r"XXX|FIXME", "placeholder left in text"),
                     (r"\[to be completed\]", "incomplete placeholder")]:
        hit = re.search(pat, body)
        ok = hit is None
        checks.append((ok, why, name))
        if not ok:
            failures.append(f"{why} in {name}")

# the draft banner must be removed before submitting, but should exist now
banner = "DRAFT" in text["manuscript"][:1200]
checks.append((banner, "draft banner present (remove at submission)",
               "manuscript"))

pending = re.search(r"\[AUTHORS: suggested reviewers", text["cover letter"])
print()
print("PENDING (expected, not failures):")
print("  - suggested reviewers not yet chosen" if pending else
      "  - none; reviewers chosen")
print("  - none; single-author paper as of 2026-11-25")

# ------------------------------------------------------------------ report
width = max(len(c[1]) for c in checks) + 2
print("=" * (width + 18))
print("PRE-SUBMISSION CONSISTENCY CHECK")
print("=" * (width + 18))
for ok, label, where in checks:
    print(f"  {'PASS' if ok else 'FAIL'}  {label:<{width}} {where}")
print()
print(f"{sum(1 for c in checks if c[0])}/{len(checks)} passed")
if failures:
    print("\nFAILURES:")
    for f in failures:
        print(f"  - {f}")
    sys.exit(1)
print("\nAll checks passed.")
