# Submission agent prompt

> For driving a computer-use agent through the submission. Written 2026-12-17 for the
> *Journal of Computer-Aided Molecular Design*. **Sign in to the journal site first**:
> the agent cannot log in for you, and must never be given a password.
>
> The prompt deliberately stops the agent before the final submit button and before
> anything involving money. Delete rule 4 only if you want it to go all the way
> unsupervised.
>
> If the venue changes, this file changes with `docs/cover-letter.md` and
> `docs/submission-checklist.md`. See decision-log entry 2026-12-17 for why this
> venue.

---

## The prompt

```
I need you to submit a manuscript for me using computer use. Work on screen, in the
browser. I am already logged in.

VENUE
Journal of Computer-Aided Molecular Design (Springer Nature). Start from the
"Submit manuscript" link on https://link.springer.com/journal/10822 and follow
whatever platform it opens. Do not navigate to a submission URL from memory.

ARTICLE TYPE
Original Paper.

FILES, all in /Users/shreyankancharla/Desktop/bbb-domain-alzheimers/docs/submission/
Upload in exactly this order, because the manuscript text cites the supplementary
files by number and the system assigns numbers in upload order:
  1. manuscript.docx          -> file type: Manuscript
  2. ESM_1.pdf                -> Supplementary / Electronic Supplementary Material
     caption: Online Resource 1. Supplementary Information S1 to S6.
  3. ESM_2.csv                -> Supplementary / Electronic Supplementary Material
     caption: Online Resource 2. Design products, all 793 structures, machine-readable CSV.
  4. ESM_3.pdf                -> Supplementary / Electronic Supplementary Material
     caption: Online Resource 3. Decision log, 31 dated entries.
  5. cover-letter.docx        -> Cover letter. If the system wants the cover letter
     pasted as text instead, open the file and paste its full contents.

If it asks for figures as separate files, they are:
  /Users/shreyankancharla/Desktop/bbb-domain-alzheimers/results/fig1_chemical_space.png
  /Users/shreyankancharla/Desktop/bbb-domain-alzheimers/results/fig2_forest.png
  /Users/shreyankancharla/Desktop/bbb-domain-alzheimers/results/fig3_domain_definitions.png
  /Users/shreyankancharla/Desktop/bbb-domain-alzheimers/results/design_proposals.png
Otherwise do not upload them: they are already embedded in manuscript.docx.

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
re-wrap it. It is 249 words, which is inside the journal's 150 to 250 rule.

KEYWORDS, six, enter as separate entries
  Alzheimer's disease
  Applicability domain
  Blood–brain barrier
  Model validation
  Pre-registration
  Virtual screening

DECLARATIONS to type into the submission interface. Springer publishes only what
the interface captures, so enter these even though they are also in the file.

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

Ethics approval:
Not applicable. This study analysed only publicly available chemical and bioactivity
data. No human participants, human data, or animals were involved.

Data availability:
All code, the pre-registration with its amendments, the dated decision log and every
result file are at https://github.com/shreyansk6-stack/bbb-domain-alzheimers
The study was pre-registered on OSF Registries: https://doi.org/10.17605/OSF.IO/UQR62

SUGGESTED REVIEWERS
None. Leave the field empty. If it is mandatory, stop and ask me rather than
inventing names.

HARD RULES
1. Choose the SUBSCRIPTION track, not Open Choice and not open access. This journal
   is hybrid, so the subscription route is free. Do NOT accept any article processing
   charge, licence fee or open access agreement, whatever discount or waiver is
   offered. If the system will not let you proceed without choosing a paid option,
   stop and ask me.
2. Do not type a password, payment detail or card number. If a login or payment
   screen appears, stop and ask me.
3. Do not invent any value. If a required field is not covered above, stop and ask.
4. STOP before clicking the final submit or confirm button. Show me the review page
   and the generated PDF proof, tell me every field you entered and every file you
   uploaded, and wait for me to say go.

AS YOU WORK
Tell me which screen you are on and what you are entering. If anything is ambiguous,
ask instead of guessing.

IF THE FORM DOES NOT MATCH THESE INSTRUCTIONS

Check in this order, and tell me what you found:

1. Facts about the paper (title, abstract, keywords, declarations, author details):
   /Users/shreyankancharla/Desktop/bbb-domain-alzheimers/docs/manuscript-submission.md
   This file wins over anything I wrote above. It is the verified source the .docx
   was built from.

2. What to do and why (upload order, captions, publishing track, reviewers):
   /Users/shreyankancharla/Desktop/bbb-domain-alzheimers/docs/submission-checklist.md
   Background and reasoning, if you need to judge a close call:
   docs/decisions.md (entry dated 2026-12-17) and docs/submission-record.md

3. The journal's own requirements: the publisher's current pages, reached from
   https://link.springer.com/journal/10822
   These were read on 2026-12-17 and may have changed since. They override both my
   instructions and the repository.

NEVER resolve a discrepancy by rewriting the paper. Do not shorten the abstract, drop
a declaration, change the title, or reword anything to fit a field. If the content
would have to change, stop and ask me.

Likely snags, and what to do:

- Abstract field wants a STRUCTURED abstract with headings (Background, Methods,
  Results, Conclusions). Ours is deliberately unstructured, which is what this
  journal asks for. Stop and ask.
- Keywords capped below six. Pre-approved: drop "Alzheimer's disease" first, since it
  is already in the title. If it is capped below five, stop and ask.
- Article type not listed as "Original Paper". Pick the closest equivalent for a
  full-length original research article, tell me which you picked, and do not pick
  Review, Perspective, Letter, Brief Communication or Short Communication.
- Supplementary file type labels differ from "Electronic Supplementary Material".
  Use whatever label the system gives for supplementary or additional files, keep the
  upload order, and keep the captions exactly as written.
- Funding asks for a dropdown or a grant number. There is no funding and no grant
  number. Choose the option meaning no funding was received. Do not leave it blank
  and do not enter a placeholder.
- Data availability asks you to pick a statement category. Choose the one meaning
  data are publicly available in a repository, and use the GitHub and OSF links above.
- A field asks for something not covered anywhere: stop and ask. Do not guess.
```

---

## Precedence, in one line

Facts about the paper come from `docs/manuscript-submission.md`; what to do comes from
`docs/submission-checklist.md`; what the journal requires comes from the publisher's
own pages, which override both. The agent never resolves a discrepancy by changing the
paper.

## After submission

Record the submission in `docs/submission-record.md`: date, manuscript ID, the files
actually uploaded, and anything the form forced that differs from the above. That file
is the history of where this paper has been and why, and it is how the next venue gets
chosen if it has to be.
