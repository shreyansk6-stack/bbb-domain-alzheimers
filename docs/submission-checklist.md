# Submission checklist — ADMET and DMPK

**State as of 2026-12-19: submitted, ID 3913. See `docs/submission-record.md`.**

Third venue. Desk rejected twice before, both times on fit and never on substance:
*Journal of Cheminformatics* on 2026-12-16 (contextualisation and breadth) and the
*Journal of Computer-Aided Molecular Design* on 2026-12-19 (scope). The second
editor's letter named cheminformatics or molecular informatics as the right home.
**Decision-log entry 32 sets the stopping rule: this is the last venue. The search
ends here.**

## The journal

| | |
|---|---|
| Title | *ADMET and DMPK* (IAPC Publishing) |
| Article type | Original scientific paper |
| Model | Diamond open access. **No APC.** CC BY. DOAJ-listed, APC flag false |
| Submission system | OJS, https://pub.iapchem.org/ojs/index.php/admet/ |
| Review | roughly four weeks to first decision |
| CiteScore | 7.5, 91st percentile |

## Why the formatting rules are asserted rather than trusted

The journal states that an **administrative fee of 1,500 EUR plus VAT may be applied
to a submission that does not comply with its author guidelines**, and a further
**250 EUR for copyediting** where the English is judged poor. That is the reason
every stated rule below is a machine assertion in `scripts/check_consistency.py`
rather than something checked by eye. A venue change means changing that one block
and nothing else.

Current state: **131/131 assertions pass.**

## What the journal requires, and where each is satisfied

| Requirement | Where | Asserted |
|---|---|---|
| Structured abstract, one paragraph, max 250 words | `docs/manuscript.md` §Abstract, 247 words | yes |
| The four sub-headings, inline, as *Background and purpose:*, *Experimental approach:*, *Key results:*, *Conclusion:* | same | yes |
| Max 6 keywords, semicolon-separated, **none using a word from the title** | `**Keywords:**` line, six | yes |
| Running title, max 5 words | `**Running title:**` line | yes |
| References as `[n] A.B. Surname, C.D. Surname. Title. Full Journal Title Vol (Year) first-last. https://doi.org/...` | `## References`, 41 entries | yes |
| References numbered by order of first appearance | enforced by `scripts/restyle_references.py`, re-checked by the gate | yes |
| In-text citations bracketed, before the punctuation | 52 converted from author-year | yes |
| Word template: A4, 2.0 cm margins, 11 pt Calibri, 1.5 line spacing | `docs/admet_reference.docx`, used as pandoc's reference document | yes, in `make_reference_docx.py` |
| Graphical abstract, separate file, max 5 cm wide | `results/toc_graphic.png`, 4.96 cm | yes, in `make_toc_graphic.py` |
| Cover letter explaining the outcome and its importance | `docs/cover-letter.md` | partly |
| **At least three referees in a separate file**, at least two from another country | `docs/suggested-referees.md`; Sweden, Italy, USA | no, read and satisfied by hand |
| Explicit conflict-of-interest paragraph | §Statements and Declarations | yes |

## The template

Using the journal's Word template is mandatory. The original is kept at
`docs/ADMET_template.doc`.

It ships as a legacy `.doc`, and macOS `textutil` converts that only by discarding
every style definition and resetting the page to US Letter in Times, so the converted
file is useless as pandoc's reference document. No LibreOffice is installed on this
machine. `scripts/make_reference_docx.py` therefore builds the reference document
from pandoc's own default, patched to the four things the journal states in words,
and verifies all four in the written file afterwards. The built `manuscript.docx`
was checked and carries A4, 2.0 cm margins, Calibri, 11 pt and 1.5 line spacing.

This matches the template's specification rather than being the template file itself.
Reading the template's own text confirmed the section order it expects, which is how
the single-paragraph abstract and the inline sub-headings were caught: the guidelines
page alone implies four separate headings, and a paper published in the journal in
November 2026 confirms the inline form.

## Files to upload, in order

All built into `docs/submission/` by `scripts/build_docx.py`.

| # | File | What it is | OJS file type |
|---|---|---|---|
| 1 | `manuscript.docx` | the manuscript, figures embedded | main manuscript |
| 2 | `cover-letter.docx` | cover letter to the editor | Other → "Cover letter" |
| 3 | `Suggested_referees.docx` | the three referees with addresses | Other → "Suggested referees" |
| 4 | `graphical_abstract.png` | 4.96 × 4.13 cm at 600 dpi | Other → "Graphical abstract" |
| 5 | `Supplementary_material.pdf` | S1 to S6, 18 pages | Other → "Supplementary material" |
| 6 | `design_proposals.csv` | the 793 domain-constrained designs | Other → "Research data" |
| 7 | `decision_log.pdf` | all 33 dated decisions | Other → "Research data" |

**One open judgement call.** The guidelines say the manuscript should be uploaded as
"a single Word .doc or .rtf file". We upload `.docx`, which is the current Word
format and what the modern OJS form accepts; the guidelines page predates it. The
risk is not zero given the non-compliance fee. If the form rejects `.docx` by
extension, stop and say so rather than converting: `textutil` would strip the
formatting the template requires, which would trade one compliance failure for a
worse one.

## Order of operations at submission

1. Register or log in at https://pub.iapchem.org/ojs/index.php/admet/ (see below).
2. `./env/bin/python -I scripts/check_consistency.py` — must be 131/131.
3. `./env/bin/python -I scripts/make_reference_docx.py`
4. `./env/bin/python -I scripts/finalize_submission.py`
5. `./env/bin/python -I scripts/build_docx.py` — must end "the built letters carry
   all three referee e-mail addresses".
6. Submit, following `docs/submission-agent-prompt.md`.
7. Record the result in `docs/submission-record.md`, then the log freezes again.

## Signing in

There is no account yet; the first step is registration, not sign-in.

1. Go to https://pub.iapchem.org/ojs/index.php/admet/user/register
2. Register with the Davidson address, `shkancharla@davidson.edu`, and tick
   "Yes, I would like to be contacted with requests to review submissions to this
   journal" only if that is wanted; it is not required to submit.
3. Confirm the address from the e-mail OJS sends, then log in at
   https://pub.iapchem.org/ojs/index.php/admet/login
4. "Make a Submission" is then on the journal's front page and under Submissions.

If `pub.iapchem.org` fails to resolve, that is a known DNS problem with this host
from this machine, not an outage: it resolves to 178.218.165.135 and `curl --resolve`
reaches it. A browser normally resolves it without trouble.

## What is deliberately not in the upload set

- `docs/manuscript.md` — the working draft, carries the DRAFT banner. Never uploaded.
- `docs/apc-waiver-request.md` — superseded. This venue charges no APC, so there is
  nothing to waive. Reinstate only for a fully open-access venue that charges.
- `docs/referees.local.md` — gitignored. Holds the three referees' e-mail addresses,
  which are substituted into the built letters at build time so that this public
  repository never carries a third party's address.
- The ORCID is still not linked to any publisher account. It is not required here.
