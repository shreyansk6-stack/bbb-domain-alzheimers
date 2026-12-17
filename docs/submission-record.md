# Submission record

`docs/decisions.md` is **frozen at 27 entries** — the state in which it was
uploaded as Additional file 3 on 2026-11-25. The manuscript and the SI both
state that count and the consistency gate asserts it, so post-submission events
are recorded here instead. If the paper comes back for revision, the log reopens
and the count is updated in all three places together.

---

## 2026-11-25 — Submitted to *Journal of Cheminformatics*

Springer Nature Snapp. **Submission ID `36b6f176-1ee6-4af3-80c5-6dae6106e100`**,
version v.1.0. Status as of 2026-11-26: Submission received (done), Technical
Check (in progress). Correspondence goes to shkancharla@davidson.edu; the
editorial office contact shown on the tracker is aysha.shafin@springernature.com.

**Uploaded**

| role | file | built from |
| --- | --- | --- |
| Manuscript | `manuscript.docx` | `docs/manuscript-submission.md` + figures 1–4 |
| Additional file 1 | `Additional_file_1_supplementary.docx` | `docs/supplementary.md` (S1–S6) |
| Additional file 2 | `design_proposals.csv` | 793 novel survivors |
| Additional file 3 | `Additional_file_3_decision_log.docx` | `docs/decisions.md`, 27 entries |
| Cover letter | `cover-letter.docx` | `docs/cover-letter.md`, internal notes stripped |

**Form answers.** Research article; single-anonymous review; no collection.
Sole author, corresponding, Davidson College, ORCID 0009-0009-8654-110X. No
competing interests; not under consideration elsewhere; no third-party material;
research data declared with the repository and OSF links; no funding;
acknowledgements blank.

**APC waiver requested at submission** — the "apply for a discount or waiver" box
was ticked, which is the only step the submission form carries. Springer emails
the corresponding author a link to a separate application that **must be
completed within 14 days, i.e. by 2026-12-09.** It needs a signed institutional
letter confirming no funding, dated within the past year.

**The September letter cannot be reused.** Peter Szanton's 2026-09-17 letter is
addressed to the editors of *Diagnostic and Prognostic Research* and names the
NHANES manuscript, so a new one is needed for this journal and title. A request
covering the questions he asked last time was drafted on 2026-11-25. For
reference, the NHANES waiver ran: requested 09-16, documentation 09-17, **full
waiver granted 09-22**.

**What was fixed in the final pass**, all on 2026-11-25: the abstract was 357
words against the journal's 350 limit and carried no Scientific Contribution
statement, which J Cheminform requires (max three sentences); declarations were
restructured into BMC's order; Figure 4 moved into the main text; the second
author was removed throughout; ten uncited references were anchored; Figures 2
and 4 were below 300 dpi. The gate grew from 55 assertions to 90.

---

## 2026-12-16 — Desk rejected by *Journal of Cheminformatics*

Returned without peer review by Karina Martinez, Editor, on submission ID
`36b6f176-1ee6-4af3-80c5-6dae6106e100`. No reviewer reports; no reviewer
obligations carry to the next venue. The APC waiver question is moot.

The letter credits the question, the confounding analysis and the AD-definition
comparison, then gives two substantive grounds plus a priority statement:

1. **Contextualisation.** "Several aspects of the underlying research question have
   been extensively explored in the cheminformatics literature"; asks for a more
   comprehensive review of the methodological literature on defining, assessing and
   comparing applicability domains.
2. **Breadth.** Asks for "a broader range of predictive models and chemical spaces"
   and a more rigorous critical discussion of findings and limitations.
3. High submission volume and editorial priority.

Ground 2 is in direct tension with §3.2 and §3.7, which establish that BACE1 cannot
be audited with public data (89 labelled compounds within Tanimoto 0.35) and that no
off-the-shelf BBB tool can be evaluated without training-set contamination. The
breadth the editor asks for is partly foreclosed by the paper's own results — which
means the framing failed to carry them, not that the results are missing.

**Not reopening the confirmatory analysis.** `scripts/confirmatory.py` stays
hash-gated and `docs/preregistration.md` stays frozen. Any added model or target
space is either a labelled exploratory extension or a separate registration.
