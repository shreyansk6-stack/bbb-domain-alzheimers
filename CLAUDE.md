# bbb-domain-alzheimers

Pre-registered methods audit: applicability domain of BBB predictors in Alzheimer's
target chemical space. **Single-author paper** (S.K.); the prospective second
author withdrew on 2026-11-25 having made no contribution.

**Status: desk rejected twice, both times on fit, never on substance. Reformatted
for *Molecular Informatics* (Wiley, hybrid, Full Paper) on 2026-12-19 and ready to
submit; not yet submitted.**

- *Journal of Cheminformatics*, 2026-12-16: contextualisation and breadth. Reframed
  the same day.
- *Journal of Computer-Aided Molecular Design*, 2026-12-19: scope. Two days after
  submission. The editor's letter named cheminformatics or molecular informatics as
  the right home, which is why the next venue is the one it is.

No analysis was reopened at any step: `scripts/confirmatory.py` still hashes to its
recorded value and every recorded number is unchanged. A Research Square preprint is
live from the second submission. See `docs/submission-record.md` for both rejections
and the full submission entries, and decision-log entry 32 for the venue reasoning and
the stopping rule.

**The stopping rule, set 2026-12-19:** if *Molecular Informatics* also declines to
review, the paper goes to *ADMET & DMPK* immediately and the venue search ends there.

**Freeze discipline.** While a submission is live, nothing in the uploaded set
changes: `docs/decisions.md` freezes at the count the manuscript and SI state, and
post-submission events go in `docs/submission-record.md`. The log is **open now, at 32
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

## Before any commit or submission

```
./env/bin/python -I scripts/check_consistency.py     # 119 assertions, must be 119/119
```

It checks every headline number in the manuscript, SI and cover letter against the
result file that produced it, and fails on leftover placeholders. It exists because a
prose-only number drifted once (§4.3 read 1,551 where the funnels give 1,516). **Any
new number that appears only in prose gets an assertion added here.** It also
asserts that every listed reference is cited in the text.

## Regenerating artifacts

```
./env/bin/python -I scripts/make_figures.py          # Figures 1, 3
./env/bin/python -I scripts/make_forest.py           # Figure 2
./env/bin/python -I scripts/make_fig4.py             # Figure 4, from recorded JSON
./env/bin/python -I scripts/make_toc_graphic.py      # TOC graphic, inside the 5 cm cap
./env/bin/python -I scripts/build_supplementary.py   # docs/supplementary.md (S1-S6)
./env/bin/python -I scripts/render_manuscript.py     # docs/manuscript.html
./env/bin/python -I scripts/finalize_submission.py   # submission copy, at submission only
```

`docs/manuscript.md` is the working draft and carries a DRAFT banner. Never upload it.
`finalize_submission.py` generates the clean copy and refuses to write one if the
consistency check fails or a placeholder survives.

## Conventions

- Decisions get a dated entry appended to `docs/decisions.md`. 32 entries so far; it
  ships as a Supporting Information data file. Headings must match `## YYYY-MM-DD — title` with an
  em dash, because the gate counts entries on that pattern.
- Git identity is local to this repo: Shreyan Kancharla <shkancharla@davidson.edu>.
- Two working copies exist: `~/Documents/bbb-domain-alzheimers` (current) and
  `~/Desktop/bbb-domain-alzheimers` (macOS file access now blocks it from the shell,
  the mirror image of the earlier problem). Everything is pushed; `git pull` whichever
  copy is behind, then delete the one that is not wanted.
