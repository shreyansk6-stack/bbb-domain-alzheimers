# bbb-domain-alzheimers

Pre-registered methods audit: applicability domain of BBB predictors in Alzheimer's
target chemical space. **Single-author paper** (S.K.); the prospective second
author withdrew on 2026-11-25 having made no contribution.

**Status: desk rejected by *Journal of Cheminformatics* on 2026-12-16**, without peer
review, **reframed the same day**, and **retargeted on 2026-12-17 to the *Journal of
Computer-Aided Molecular Design*** (Springer Nature, hybrid, Original Paper), which is
where it now goes. No analysis was reopened at either step. The package is formatted to
that journal's rules and ready to upload; see `docs/submission-checklist.md` for the
order of operations, `docs/submission-record.md` for the rejection and the response,
and decision-log entry 31 for why this venue and what the alternatives were. The APC
question is moot on the subscription track.

`docs/decisions.md` reopened with the rejection and stands at **31 entries**; the count
is parsed from the file and asserted against the manuscript and the SI, so it cannot
drift.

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
./env/bin/python -I scripts/check_consistency.py     # 115 assertions, must be 115/115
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
./env/bin/python -I scripts/build_supplementary.py   # docs/supplementary.md (S1-S6)
./env/bin/python -I scripts/render_manuscript.py     # docs/manuscript.html
./env/bin/python -I scripts/finalize_submission.py   # submission copy, at submission only
```

`docs/manuscript.md` is the working draft and carries a DRAFT banner. Never upload it.
`finalize_submission.py` generates the clean copy and refuses to write one if the
consistency check fails or a placeholder survives.

## Conventions

- Decisions get a dated entry appended to `docs/decisions.md`. 31 entries so far; it
  ships as Online Resource 3. Headings must match `## YYYY-MM-DD — title` with an
  em dash, because the gate counts entries on that pattern.
- Git identity is local to this repo: Shreyan Kancharla <shkancharla@davidson.edu>.
- Two working copies exist: `~/Desktop/bbb-domain-alzheimers` (current) and
  `~/Documents/bbb-domain-alzheimers` (was macOS-TCC-blocked). Everything is pushed;
  `git pull` the Documents copy before using it, then delete whichever is unwanted.
