# bbb-domain-alzheimers

Pre-registered methods audit: applicability domain of BBB predictors in Alzheimer's
target chemical space. **Single-author paper** (S.K.); the prospective second
author withdrew on 2026-11-25 having made no contribution.

**Status: desk rejected three times, never on substance. No venue is queued and the
stopping rule set on 2026-12-19 has run out. A new decision is needed; see
`docs/benchmark-project-plan.md` for the proposed follow-on project.**

- *Journal of Cheminformatics*, 2026-12-16: contextualisation and breadth. Reframed
  the same day.
- *Journal of Computer-Aided Molecular Design*, 2026-12-19: scope. Two days after
  submission. The editor's letter named cheminformatics or molecular informatics as
  the right home.
- *ADMET and DMPK*, 2026-12-20: "importance and novelty that fall below the
  requirements". One day after submission, OJS submission ID 3913. The first letter to
  judge the work rather than its fit, and still nothing disputing a number, a method
  or a conclusion.

No analysis was reopened at any step: `scripts/confirmatory.py` still hashes to its
recorded value and every recorded number is unchanged. **No preprint is live.** The
Research Square "In Review" preprint opted into at the second submission never posted,
because In Review posts only after a journal clears its initial checks and that journal
desk-rejected in two days; this was verified against Crossref. See
`docs/submission-record.md` for all three rejections and the full submission entries,
decision-log entry 32 for the venue reasoning and the stopping rule, and entry 33 for
the reformatting and what the journal's Word template revealed.

**The venue list is exhausted.** *ADMET and DMPK* was the last venue under the stopping
rule and it declined. *Molecular Informatics* was prepared and then dropped before
submitting, and stays unavailable: its Editorial Manager site reads "Site under
development. Do not use for live manuscript submission", re-checked 2026-12-20, Wiley's
own journal page states free-format submission is not accepted, and the acceptance rate
is 8%. **Do not propose it as an unused venue.** Options under discussion with SK are a
ChemRxiv preprint, a reframe around the confounding and AD-disagreement results for a
soundness-reviewed venue such as PLOS ONE, or shelving the paper in favour of the
benchmark project.

**Freeze discipline.** While a submission is live, nothing in the uploaded set
changes: `docs/decisions.md` freezes at the count the manuscript and SI state, and
post-submission events go in `docs/submission-record.md`. The log is **open now, at 33
entries**, because a decision has come back; it freezes again at the next submission.
The count is parsed from the file and asserted against the manuscript and the SI, so
it cannot drift.

Start by reading `docs/submission-checklist.md` — it holds current state, what is
ready, what is waiting, and the order of operations at submission. Do not duplicate
that content here.

## Hard constraints — do not violate

- **Never edit or re-run `scripts/confirmatory.py`.** It is SHA-256 hash-gated via
  `scripts/gate.py`; the confirmatory analysis is closed. Numbers come from
  `results/confirmatory_real.{json,txt}`. Anything needing those internals parses the
  recorded text.
- **`docs/preregistration.md` is frozen.** Amendments are appended and labelled post
  hoc; the registered text is never altered. One exception, made deliberately on
  2026-11-25 at the author's instruction: the authorship lines and section 13 were
  edited to match the OSF contributor removal, each labelled "Amended 2026-11-25".
- **`data/` stays gitignored.** ChEMBL is CC BY-SA; redistribution would trigger
  share-alike.
- **Run anything touching downloaded data with `python3 -I`** and pass data paths as
  arguments.
- **Use a generic User-Agent for external API calls.** Never send the user's personal
  email to an external service.
- **Never commit a third party's e-mail address.** Referees' addresses go in the
  gitignored `docs/referees.local.md`; the editorial contacts named in rejection
  letters are referred to, not recorded.
- **`scripts/restyle_references.py` is not idempotent.** It converts author-year
  citations to brackets and rebuilds the list; running it twice would renumber an
  already-numbered document. Restore `docs/manuscript.md` before any rerun.

## Before any commit or submission

```
./env/bin/python -I scripts/check_consistency.py     # 131 assertions, must be 131/131
```

It checks every headline number in the manuscript, SI and cover letter against the
result file that produced it, and fails on leftover placeholders. It exists because a
prose-only number drifted once (§4.3 read 1,551 where the funnels give 1,516). **Any
new number that appears only in prose gets an assertion added here.** It also
asserts that every listed reference is cited in the text, that the numbering is
contiguous, and that references first appear in numerical order, which is the order
this journal requires.

## Regenerating artifacts

```
./env/bin/python -I scripts/make_figures.py          # Figures 1, 3
./env/bin/python -I scripts/make_forest.py           # Figure 2
./env/bin/python -I scripts/make_fig4.py             # Figure 4, from recorded JSON
./env/bin/python -I scripts/make_toc_graphic.py      # TOC graphic, inside the 5 cm cap
./env/bin/python -I scripts/make_reference_docx.py   # Word reference doc: A4, Calibri 11, 1.5
./env/bin/python -I scripts/fetch_refs.py            # reference metadata from Crossref
./env/bin/python -I scripts/restyle_references.py    # ADMET reference style; run once, not idempotent
./env/bin/python -I scripts/build_supplementary.py   # docs/supplementary.md (S1-S6)
./env/bin/python -I scripts/render_manuscript.py     # docs/manuscript.html
./env/bin/python -I scripts/finalize_submission.py   # submission copy, at submission only
```

`docs/manuscript.md` is the working draft and carries a DRAFT banner. Never upload it.
`finalize_submission.py` generates the clean copy and refuses to write one if the
consistency check fails or a placeholder survives.

## Conventions

- Decisions get a dated entry appended to `docs/decisions.md`. 33 entries so far; it
  ships as research data. Headings must match `## YYYY-MM-DD — title` with an
  em dash, because the gate counts entries on that pattern. New prose carries no em
  dashes; the headings are the one exception, and only because the gate's regex needs
  them.
- `docs/referees.local.md` is gitignored and holds the three referees' e-mail
  addresses. `build_docx.py` substitutes them into the built letters, so the public
  repository never carries a third party's address.
- Git identity is local to this repo: Shreyan Kancharla <shkancharla@davidson.edu>.
- Two working copies exist: `~/Documents/bbb-domain-alzheimers` (current) and
  `~/Desktop/bbb-domain-alzheimers` (macOS file access now blocks it from the shell,
  the mirror image of the earlier problem). Everything is pushed; `git pull` whichever
  copy is behind, then delete the one that is not wanted.
