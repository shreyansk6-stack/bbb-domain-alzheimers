# Prompt for the computer-use agent — ADMET and DMPK

Paste everything between the rules into Claude on the desktop, with screen control
enabled. It was rewritten on 2026-12-19 for *ADMET and DMPK* and its OJS system;
earlier versions targeted Snapp and Editorial Manager and do not apply.

---

You are going to submit a manuscript to the journal *ADMET and DMPK* through its
online submission system. Everything you need is already built and sitting on disk.
Work carefully and stop rather than guess.

## The files

They are in `/Users/shreyankancharla/Documents/bbb-domain-alzheimers/docs/submission/`:

| # | File | What it is |
|---|---|---|
| 1 | `manuscript.docx` | the manuscript, figures embedded |
| 2 | `cover-letter.docx` | cover letter to the editor |
| 3 | `Suggested_referees.docx` | three referees with e-mail addresses |
| 4 | `graphical_abstract.png` | the graphical abstract |
| 5 | `Supplementary_material.pdf` | supplementary material S1 to S6 |
| 6 | `design_proposals.csv` | research data, the 793 designs |
| 7 | `decision_log.pdf` | research data, the full decision log |

## Facts about the paper

Read these from `docs/manuscript-submission.md` if you need them in full; the
short form is here.

- **Title:** Applicability domain of blood-brain barrier predictors in Alzheimer's
  target chemical space: a methods audit and domain-constrained design
- **Running title:** Applicability domain of BBB predictors
- **Article type:** Original scientific paper
- **Author, sole:** Shreyan Kancharla, Davidson College, Davidson, North Carolina,
  USA. Corresponding author. E-mail `shkancharla@davidson.edu`.
- **Abstract:** copy the whole abstract from the manuscript, one paragraph, keeping
  the four inline sub-headings. Do not retype it; copy and paste.
- **Keywords:** Cheminformatics; Confounding; Model validation; Pre-registration;
  QSAR; Virtual screening
- **Funding:** none.
- **Conflict of interest:** none.
- **Preprint:** none is live. A Research Square "In Review" preprint was opted into
  at the previous submission but never posted, because that journal desk-rejected
  before the checks that trigger posting. If a form asks, the answer is no.

## Step 1 — the account

There is no account yet.

1. Open https://pub.iapchem.org/ojs/index.php/admet/user/register
2. Register with the name Shreyan Kancharla, affiliation Davidson College, country
   United States, and e-mail `shkancharla@davidson.edu`.
3. If it asks for a password, **stop and ask the person to type it**. Never type a
   password yourself.
4. Confirm the address from the e-mail the system sends, then log in.

If the site does not load at all, say so and stop; do not try mirrors or caches.

## Step 2 — the submission, which this journal runs in eight steps

Its own published procedure, which the form follows:

1. Log in.
2. Start a new submission.
3. Tick the compliance statements. They are true: the manuscript conforms to the
   guidelines, it is original, it is not under consideration elsewhere, and it is
   not preprinted. **Read each one anyway before ticking it.** If any statement says
   something that is not true of this paper, stop and ask.
4. Upload the **main manuscript as a single file**: `manuscript.docx`.
5. Enter the metadata: authors, title, abstract, keywords.
6. Upload the rest as supplementary files, in the order listed in the table above.
7. On the supplementary metadata page, set each file's type. For the cover letter
   and the referees file the journal says to select **"Other"** and then name the
   file in the field that follows. Use these names: "Cover letter", "Suggested
   referees", "Graphical abstract", "Supplementary material", "Research data".
8. Confirm the submission.

## Hard rules

- **Never accept a charge.** This journal has no APC, but it can levy a 1,500 EUR
  administrative fee for a non-compliant submission and 250 EUR for copyediting. If
  any screen asks for payment, a card, or agreement to a fee, **stop and ask the
  person**. Do not click through it.
- **Never type a password or any payment detail.**
- **Never invent a value.** If a required field has no answer in these notes or in
  the manuscript, stop and ask.
- **Stop before the final submit** and show the person the review page. Do not press
  the last button until they say to.
- **Never resolve a disagreement by changing the paper.** See the next section.

## If the form and these notes disagree

This has a settled order of precedence. Follow it rather than improvising.

1. **What the journal requires** comes from the publisher's own current pages and
   the form in front of you. These override everything below. The form is live; these
   notes were written on 2026-12-19 and the site may have changed since.
2. **What to do** comes from
   `docs/submission-checklist.md`. It holds the upload order, the file types, and the
   open judgement calls.
3. **Facts about the paper** come from `docs/manuscript-submission.md`. That file is
   the manuscript as submitted. Where these notes and that file differ about a number,
   a title or a statement, **the manuscript wins**.

And the rule that matters most: **the paper is not edited to fit the form.** If the
form demands something the manuscript does not contain, or contradicts it, stop and
report it. Do not retype the abstract to fit a character limit, do not drop a keyword
to fit a count, do not reword a declaration. Those are decisions for the author, and
each of them is machine-asserted in the repository, so a quiet change here would
break a check there.

Two known places this may bite:

- **The abstract field may have a character limit** rather than a word limit. The
  abstract is 247 words. If it will not fit, stop and ask; do not trim it.
- **The upload may refuse `.docx`.** The guidelines say "a single Word .doc or .rtf
  file", which predates `.docx`. If the form rejects the extension, stop and say so.
  Do not convert the file: converting would strip the Calibri, A4 and 1.5 spacing the
  journal's template requires, trading one compliance failure for a worse one.

## When it is done

Report back with: the submission ID, the tracking URL, the exact list of files as the
system shows them with their assigned types, every declaration as entered, and
anything the form asked that these notes did not cover. That report goes into
`docs/submission-record.md`.

---

## Note on what this prompt deliberately does not do

It does not give the agent the author's ORCID, because it is not linked to any
publisher account and the journal does not require it. It does not give it any
password. It does not let it accept a charge, and it does not let it press the final
submit button on its own.

The referees' e-mail addresses are inside `Suggested_referees.docx` already, so the
agent never has to type them and they never appear in this prompt, which is committed
to a public repository.
