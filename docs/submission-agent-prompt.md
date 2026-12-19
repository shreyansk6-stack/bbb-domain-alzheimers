# Submission agent prompt

> For driving a computer-use agent through the submission. Rewritten 2026-12-19 for
> *Molecular Informatics*, after the *Journal of Computer-Aided Molecular Design* desk
> rejected the paper on scope. **Sign in to Editorial Manager first**: the agent
> cannot log in for you, and must never be given a password.
>
> The prompt stops the agent before the final submit button and before anything
> involving money. Delete rule 4 only if you want it to go all the way unsupervised.
>
> If the venue changes, this file changes with `docs/cover-letter.md` and
> `docs/submission-checklist.md`. See decision-log entry 32 for why this venue and for
> the stopping rule.

---

## The prompt

```
I need you to submit a manuscript for me using computer use. Work on screen, in the
browser. I am already logged in.

VENUE
Molecular Informatics (Wiley). The submission system is Editorial Manager at
https://www.editorialmanager.com/minf, which is the address in the journal's author
guidelines. If it does not resolve, reach the submission link from the journal's page
on Wiley Online Library rather than guessing a URL.

ARTICLE TYPE
Full Paper. Not a Communication, Review, Minireview, Methods Corner or Application
Note.

FILES, all in /Users/shreyankancharla/Documents/bbb-domain-alzheimers/docs/submission/
  1. manuscript.docx              -> Main Document. This journal wants one Word file
     with tables and graphics embedded in the text. Do NOT upload the figures
     separately at this stage and do not choose the file designation "Image" for it.
  2. Supporting_Information.pdf   -> Supporting Information
     caption: Supporting Information S1 to S6.
  3. design_proposals.csv         -> Supporting Information
     caption: Supporting data file. All 793 design products, machine-readable.
  4. decision_log.pdf             -> Supporting Information
     caption: Supporting data file. Decision log, 32 dated entries.
  5. toc_graphic.png              -> Table of Contents graphic / TOC image. Colour,
     4.96 cm wide, inside the journal's 5 cm cap.
  6. cover-letter.docx            -> Cover letter. If the system wants it pasted as
     text instead, open the file and paste its full contents.

TITLE (copy exactly, including the en dash in "blood-brain")
Applicability domain of blood–brain barrier predictors in Alzheimer's target
chemical space: a methods audit and domain-constrained design

AUTHOR
Sole author, add no co-author.
  Shreyan Kancharla
  Davidson College, Davidson, North Carolina, USA
  shkancharla@davidson.edu
  ORCID: 0009-0009-8654-110X
  Corresponding author: yes

ABSTRACT
Open manuscript.docx and copy the abstract verbatim. Do not rewrite, shorten or
re-wrap it. It is 996 characters, inside the journal's 600 to 1000 rule.

KEYWORDS, five, in this order, which is alphabetical and is what the journal asks for
  Applicability domain
  Blood–brain barrier
  Cheminformatics
  Pre-registration
  Virtual screening
If the system offers a keyword catalogue, pick the catalogue's own wording for at
least two of these, preferring Cheminformatics and Virtual screening, and keep the
list alphabetical.

DECLARATIONS to type into the submission interface, even though they are also in the
file.

Competing interests:
The author declares no competing interests.

Funding:
This research received no specific grant from any funding agency in the public,
commercial or not-for-profit sectors. No compound reported here was synthesised or
assayed; all costs were computational.

Author contributions:
S.K. is the sole author. S.K. conceived the study, wrote the pre-registration,
implemented the analysis, produced the figures, drafted the manuscript, and read and
approved the final version, and accepts accountability for all aspects of the work.

The assessment of the transformation catalogue, the curation criteria and the property
window was made by the author from the published literature rather than by a
practising medicinal chemist, and is documented in full in the project repository
(docs/catalogue-review.md). It is reported as a limitation in Section 4.4.

Ethics approval:
Not applicable. This study analysed only publicly available chemical and bioactivity
data. No human participants, human data, or animals were involved.

Data availability:
All code, the full pre-registration with amendments, the dated decision log, the
systematic literature search record and every result file are at
https://github.com/shreyansk6-stack/bbb-domain-alzheimers, registered against commit
134ab60.

The data/ directory is not redistributed: ChEMBL is CC BY-SA 3.0 and share-alike would
propagate to the repository. docs/data-manifest.sha256 pins the exact registered
snapshot. B3DB is CC0 and available from the authors' repository.

Registration: OSF Registries, 2026-11-19, https://doi.org/10.17605/OSF.IO/UQR62.
Foreknowledge declared as "authors have observed the data, but have not performed the
proposed analyses". Amendments A1 (2026-11-19) and A2 (2026-11-21) are in
docs/preregistration.md; A2 is post hoc and labelled wherever reported.

PRIOR POSTING
If asked whether the work has been posted or published before: it is posted as a
preprint on Research Square under CC BY, deposited through Springer Nature's In Review
service at a previous submission. It is NOT published and NOT under consideration
anywhere. The cover letter already states this. Answer honestly and do not omit it.

SUGGESTED REVIEWERS
None. Leave the field empty. If it is mandatory, stop and ask me rather than
inventing names.

HARD RULES
1. This is a hybrid journal and the subscription route is free. Do NOT accept any
   article publication charge, licence fee or open access agreement, whatever discount
   or waiver is offered. Wiley usually asks after acceptance; if it asks now and will
   not let you proceed without a paid option, stop and ask me.
2. Do not type a password, payment detail or card number. If a login or payment screen
   appears, stop and ask me.
3. Do not invent any value. If a required field is not covered above, stop and ask.
4. STOP before clicking the final submit or approve button. This system builds a PDF
   proof and requires the author to view and approve it: show me that proof, tell me
   every field you entered and every file you uploaded, and wait for me to say go.

AS YOU WORK
Tell me which screen you are on and what you are entering. If anything is ambiguous,
ask instead of guessing.

IF THE FORM DOES NOT MATCH THESE INSTRUCTIONS

Check in this order, and tell me what you found:

1. Facts about the paper (title, abstract, keywords, declarations, author details):
   /Users/shreyankancharla/Documents/bbb-domain-alzheimers/docs/manuscript-submission.md
   This file wins over anything I wrote above. It is the verified source the .docx was
   built from.

2. What to do and why (upload order, captions, publishing track, reviewers):
   /Users/shreyankancharla/Documents/bbb-domain-alzheimers/docs/submission-checklist.md
   Background and reasoning: docs/decisions.md (entry dated 2026-12-19) and
   docs/submission-record.md

3. The journal's own requirements: the current author guidelines on Wiley Online
   Library. Those read for this package date from 2022 and may have changed. They
   override both my instructions and the repository.

NEVER resolve a discrepancy by rewriting the paper. Do not shorten the abstract, drop
a declaration, change the title, or reword anything to fit a field. If the content
would have to change, stop and ask me.

Likely snags, and what to do:

- Abstract field wants a word count rather than characters, or wants a structured
  abstract. Ours is unstructured and 996 characters, which is what this journal asks
  for. If it will not fit, stop and ask.
- Keyword catalogue will not accept one of the five. Substitute the catalogue's
  nearest wording, keep the list alphabetical and at five or fewer, and tell me what
  you changed.
- It asks for a "short text justifying why the manuscript should appear in Molecular
  Informatics". That is the cover letter. Paste the cover letter, or its first three
  paragraphs if the field is short.
- It asks for a graphical abstract as well as a TOC graphic. Use toc_graphic.png for
  both and tell me.
- Supporting Information must be a single file. Upload Supporting_Information.pdf as
  the Supporting Information and the other two as additional or data files under
  whatever label exists. Do not merge the CSV into a PDF: it has to stay
  machine-readable.
- Funding asks for a dropdown or grant number. There is no funding and no grant
  number. Choose the option meaning no funding was received. Do not leave it blank and
  do not enter a placeholder.
- A field asks for something not covered anywhere: stop and ask. Do not guess.
```

---

## Precedence, in one line

Facts about the paper come from `docs/manuscript-submission.md`; what to do comes from
`docs/submission-checklist.md`; what the journal requires comes from the publisher's
own current pages, which override both. The agent never resolves a discrepancy by
changing the paper.

## After submission

Record it in `docs/submission-record.md`: date, manuscript number, the files actually
uploaded, and anything the form forced that differs from the above. Then freeze
`docs/decisions.md` at the count the manuscript and SI state, and keep post-submission
events in the submission record until a decision comes back.
