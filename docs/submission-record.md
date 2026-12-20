# Submission record

`docs/decisions.md` is **frozen at 33 entries**. It was uploaded at 27 entries to
*Journal of Cheminformatics* on 2026-11-25, at 31 to the *Journal of Computer-Aided
Molecular Design* on 2026-12-17, and at 33 to *ADMET and DMPK* on 2026-12-19. The
manuscript and the SI both state the current count and the consistency gate asserts
it, so while a submission is live, post-submission events are recorded here rather
than in the log.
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

## 2026-12-16, Desk rejected by *Journal of Cheminformatics*

Returned without peer review by Karina Martinez, Editor, on submission ID
`36b6f176-1ee6-4af3-80c5-6dae6106e100`. No reviewer reports; no reviewer obligations carry to the next venue. The APC waiver question is moot.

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
breadth the editor asks for is partly foreclosed by the paper's own results, which
means the framing failed to carry them, not that the results are missing.

**Not reopening the confirmatory analysis.** `scripts/confirmatory.py` stays
hash-gated and `docs/preregistration.md` stays frozen. Any added model or target
space is either a labelled exploratory extension or a separate registration.

### What was done in response, same day

The reframe is recorded in `docs/decisions.md` (entries 28 to 30) and the methodology
search in `docs/literature-search-ad-methodology.md`. In summary: a new §1.2 placing
the audit against the applicability-domain methodology literature; §3.5 rewritten,
because the leverage/Mahalanobis equivalence it presented as a finding is a textbook
identity and is now reported as a positive control, with the disagreement claim
credited to Hanser et al. (2016) and the Jaccard quantification retained as the
contribution; §3.3 and §4.1 reading the bounded primary effect against Klingspohn et
al. (2017); two further limitations in §4.4; an abstract that leads with the
confounding decomposition rather than the null; and eighteen references, each verified
field by field against Crossref.

**Ground 2 was deliberately not met.** No model and no target space was added. Doing so
would mean breaking the registration or appending an exploratory extension that does
not answer the question, and the breadth requested is substantially foreclosed by §3.2
and §3.7. `scripts/confirmatory.py` is unchanged and its recorded SHA-256 still
matches; `docs/preregistration.md`, `results/confirmatory_real.*` and
`results/design_proposals.csv` are byte-identical to the submitted state.

**The venue was settled on 2026-12-17**: the *Journal of Computer-Aided Molecular
Design*, Springer Nature, hybrid, as an Original Paper. The four candidates were read
against their publishers' own guidelines rather than third-party indexes. The decisive
evidence is that this journal published Mora et al. 2024, a critical
applicability-domain analysis carrying no experimental validation, which calls for
exactly the validation performed here: a demonstrated precedent at the venue for this
genre of paper, which is what the desk rejection put in doubt. The scope clause giving
priority to papers with experimental validation is a real risk and is recorded as such
in decision-log entry 31, along with the comparable clause carried by every
alternative. No APC applies on the subscription track;
`docs/apc-waiver-request.md` stays superseded and out of the upload set, to be
reinstated only for a fully open-access venue.

**The package was reformatted to that journal the same day.** The abstract went to 249
words from 346 and lost the Scientific contribution heading, which was a *Journal of
Cheminformatics* requirement; keywords went from eight to six; Declarations became
Statements and Declarations; Additional files 1 to 3 became Online Resources 1 to 3,
built as ESM_1.pdf, ESM_2.csv and ESM_3.pdf. The consistency gate now asserts the new
desk-check rules and stands at 115 assertions. No analysis was reopened, and every
recorded number is unchanged.

**Open item: submission itself**, which is the author's action. The order of operations
is in `docs/submission-checklist.md`.


---

## 2026-12-17 — Submitted to the Journal of Computer-Aided Molecular Design

**Submitted** 17 December 2026, Springer Nature, hybrid. Status at submission:
Technical Check. Queries go to the corresponding author's institutional address.

| | |
| --- | --- |
| Submission ID | `92840f64-eaf9-4449-8fb5-c1f07f784f3c`, version v.1.0 |
| Manuscript number | none assigned; the tracker shows the submission ID only |
| Tracking page | <https://submission.springernature.com/submission-details/92840f64-eaf9-4449-8fb5-c1f07f784f3c> |
| Editorial office | a named Springer Nature coordinator; the address is in the submission system and is deliberately not recorded in this public repository |
| Article type | Research (the platform does not offer the older Original Paper label) |
| Peer review | single anonymous |
| Collection | none |
| Author | sole and corresponding |

**Files, in upload order**: `manuscript.docx`, `ESM_1.pdf`, `ESM_2.csv`, `ESM_3.pdf`,
plus `cover-letter.docx`. The order matters because the manuscript cites the
supplementary files as Online Resources 1 to 3 and the platform numbers them as
uploaded.

**Declarations as entered**: no competing interests, no funding, no third-party
material, not published or under consideration elsewhere, acknowledgements blank.

**Two statements were entered in full rather than in the short form first drafted.**
The platform publishes what the interface captures, not what the manuscript file says,
so the Data availability and Author contributions statements were pasted from
`docs/manuscript-submission.md`. They differ from the manuscript only in formatting
forced by a plain-text field: "Section 4.4" for "4.4" with a section sign, and no
backticks or markdown links. Both substantive clauses that the short form had dropped
are therefore in the published record: that `data/` is not redistributed because
ChEMBL is CC BY-SA, which also carries the attribution for the ChEMBL-derived parent
structures in `ESM_2.csv`; and that the transformation catalogue was assessed by the
author from the literature rather than by a practising medicinal chemist.

**Opted in to the Research Square preprint** (In Review), CC BY 4.0, permanent. No DOI
assigned yet. The reasoning: the manuscript, the registration, the code and the
decision log are already public under the author's name, so a preprint adds a
permanent public copy and a DOI for the paper itself rather than new exposure, and it
is the option consistent with a paper arguing that the field should show its working.
The one accepted cost is that ACS preprint policy is journal-dependent, which could
complicate a later submission to *Journal of Chemical Information and Modeling*, the
fourth and last venue on the candidate list.

**No charge was accepted.** The platform did not ask for a subscription or open access
choice at submission; on a hybrid title that choice arises after acceptance.
`docs/apc-waiver-request.md` stays superseded.

**What the form did not capture**, and where each lives instead:

- Keywords and ORCID: on the manuscript title block.
- Ethics statement and the Use of generative AI declaration: in the manuscript's
  Statements and Declarations.
- The three Online Resource captions: in the manuscript's Supplementary Information
  section, and in the title block of each ESM file.
- The funding statement's wording: the form took only "No". The full sentence is in
  the manuscript.

**Open item: the ORCID is not linked to the Springer Nature account**, and the
submission form had no ORCID field, so it currently reaches the article only through
the manuscript title block. Linking it needs an ORCID sign-in and is the author's
action, on the account's Linked accounts page. Worth doing before acceptance.


---

## 2026-12-19 — Desk rejected by the Journal of Computer-Aided Molecular Design

**Returned without review on 2026-12-19**, two days after submission, on submission ID
`92840f64-eaf9-4449-8fb5-c1f07f784f3c`. Editor: F. Javier Luque.

**The ground, in the letter's words.** The relevance of the question is appreciated,
"relative to the proper adequacy of the domain applicability to BBB to chemical
targeting AChE and BACE1", but the manuscript "does not properly fit the scope of
Journal of Computer-Aided Molecular Design". Rather, "your study would be better
suited for a journal specialized in cheminformatics of molecular informatics".

**This is the risk entry 31 recorded, firing.** That entry accepted a known exposure
to the journal's scope clause on experimental validation, on the strength of the Mora
et al. 2024 precedent. The precedent did not carry. Nothing in the letter engages a
number, a method or a conclusion.

**Two rejections, both on fit.** Neither editor has disputed the content. The useful
reading is that an audit with a bounded primary endpoint gives a triaging editor no
obvious reason to spend reviewer time, and that the fix is to make the reason
unmissable in the first lines an editor reads rather than to keep changing what the
paper says. The cover letter was accordingly cut by about 40% and rebuilt so that the
answer to the next journal's own scope clause is in the opening paragraph.

**What the submission produced that is worth keeping.** *(Corrected 2026-12-20: this
entry originally said the Research Square preprint was live. It never posted. In Review
posts only once a journal clears its initial checks, and JCAMD desk rejected in two
days, so no preprint exists and none of the reasoning below may rely on one.)* The
referral itself is an asset: an editor
at a Springer Nature cheminformatics title stating in writing that this belongs in
molecular informatics is evidence of fit, and it is quoted in the next cover letter
rather than concealed.

**Next venue: *Molecular Informatics*** (Wiley, hybrid, Full Paper), which was second
on the ranked list and which this letter names. Reformatted the same day: abstract to
996 characters against its 600 to 1000 rule, five keywords in alphabetical order
against its maximum of five, Online Resources renamed Supporting Information, and a
table-of-contents graphic produced within the journal's 5 cm width cap
(`scripts/make_toc_graphic.py`). Wiley lists the journal as free format at initial
submission, so the references were not restyled. The gate now asserts the new rules
and stands at 119 assertions.

**A stopping rule was set, before the next letter rather than after it.** If
*Molecular Informatics* also declines to review, the paper goes to *ADMET & DMPK*
immediately and the venue search ends. See decision-log entry 32.

**No analysis was reopened.** Every recorded number is unchanged and
`scripts/confirmatory.py` still hashes to its recorded value.

---

## 2026-12-19 — Submitted to *ADMET and DMPK*

OJS 3.4 at pub.iapchem.org. **Submission ID 3913.** Tracking:
https://pub.iapchem.org/ojs/index.php/admet/authorDashboard/submission/3913. The form
reported "Submission complete" and OJS e-mailed a confirmation. This is the last venue
under the stopping rule in decision-log entry 32.

Entered through the Playwright browser from Claude Code. The author logged in by hand
and approved the three judgement calls below and the final submit.

**Files, with the types the form assigned**

| file | OJS type |
| --- | --- |
| `manuscript.docx` | Article Text |
| `cover-letter.docx` | Cover letter |
| `Suggested_referees.docx` | Other files |
| `graphical_abstract.png` | Graphical abstract |
| `Supplementary_material.pdf` | Supplementary Material |
| `design_proposals.csv` | Other files |
| `decision_log.pdf` | Other files |

The form accepted `.docx`, so the open question in the checklist about `.doc`/`.rtf`
did not arise. The notes expected an "Other" type with a free-text name. On this form
"Other" only opens the full type list, and the list has dedicated Cover letter and
Graphical abstract types, so those were used. Files carry their own filenames.

**Form answers.** Section: Modelling and simulation (the notes named none; the author
chose it). Title, abstract (one paragraph, four bold inline sub-headings), six keywords
and all 41 references copied from `docs/manuscript-submission.md`. Sole author and
primary contact, Davidson College, United States; the account shows ORCID
0009-0009-8654-110X. Supporting agencies, funders and comments for the editor left
blank (no funding). The submission checklist was ticked as one box covering five
statements: authorised submitter, not published or under consideration elsewhere,
original, cover letter with at least three referees as a separate file, and awareness
that the administration fee may apply to a non-compliant submission. The journal's APC
page confirms there is no charge for a compliant submission. Privacy consent and the
CC BY 4.0 copyright statement were agreed. No payment screen appeared.

**Fixed during submission.** The abstract in the built manuscript read "held- out",
"near- guaranteed" and "B3DB- trained": the source wrapped those words at the hyphen,
and the build joined the lines with a space. The lines were joined (commit `5ed96e2`),
the gate re-run at 131/131 and the files rebuilt before upload. The same wrap appears
three times in `docs/decisions.md` (around lines 295, 972 and 1085) and so in
`decision_log.pdf`. It was left alone because the log is frozen research data.

---

## 2026-12-20 — Desk rejected by *ADMET and DMPK*

Returned without review on 2026-12-20, one day after submission, on submission ID 3913.
Editor: Zoran Mandić.

**The ground, in the letter's words.** After "a preliminary assessment" the paper "was
not selected for further review and publication due to the ratings of importance and
novelty that fall below the requirements for publication in ADMET and DMPK".

**Three desk rejections, no peer review, and the ground has moved.** The first two were
fit and scope. This one is the first to judge the work itself, and it names importance
and novelty rather than anything the paper gets wrong. No editor has yet disputed a
number, a method or a conclusion.

**The venue list set in entry 32 is now exhausted.** *Molecular Informatics*, the one
title a rejecting editor named, remains unsubmittable: editorialmanager.com/minf still
carried "Site under development. Do not use for live manuscript submission" when checked
on 2026-12-20, and Wiley's page for the title says it does not accept preprints and is
not free-format. The stopping rule in entry 32 has therefore run out, and a new decision
is needed rather than a fourth attempt at the same framing.

**No analysis was reopened.** `scripts/confirmatory.py` still hashes to its recorded
value and every number is unchanged.
