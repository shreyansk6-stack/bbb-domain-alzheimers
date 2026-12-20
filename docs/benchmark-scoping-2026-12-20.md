# Benchmark scoping study, 2026-12-20

Run before committing to the curation scope in `docs/benchmark-project-plan.md`, open
question 2. Three things were checked: whether provenance tracking is feasible, how many
clean compounds could exist, and whether the idea is already taken. The third is the one
that matters.

## 1. Provenance tracking is cheaper than expected

B3DB ships a per-compound `reference` column holding pipe-separated source codes
(`R2|R25|R46|`) against 50 source compilations, and
`data_curation/raw_data/raw_data_summary.tsv` maps every code to a full citation. 49 of
the 50 carry a parseable year; none of the 7,807 compounds lacks a dated source.

So the compilation-level provenance join is a scripting job, not a curation job. It was
built and run during this scoping study. **Primary-measurement-level provenance is still
manual**, and the compilation date is an upper bound on when a measurement became public,
not the measurement date.

## 2. Accrual rate, and what it implies about yield

First appearance of each compound, by the earliest dated source that contains it:

| year | new compounds | cumulative |
| --- | --- | --- |
| 2012 | 661 | 3,935 |
| 2015 | 142 | 4,077 |
| 2017 | 285 | 4,362 |
| 2018 | 1,141 | 5,503 |
| 2019 | 1,297 | 6,800 |
| 2020 | 1,007 | 7,807 |

Source years span 1996 to 2020, so **B3DB contains nothing that postdates its own
freeze**, and a B3DB-trained tool has a clean set of exactly zero inside B3DB. New
curation is not optional; it is the project.

Recent accrual runs at roughly 1,000 to 1,300 compounds per year. Extrapolated across
2022 to 2026 that is 5,000 to 6,500 compounds. **Treat that as a hard upper bound.** These
are first appearances in compilations, and compilations aggregate decades of older primary
measurements, so most of a given year's intake is not new measurement. A realistic yield
is plausibly 10 to 30 percent of it, in the high hundreds to low thousands. Enough either
way.

Europe PMC, queried the same day: 1,701 records for 2022 to 2026 mentioning logBB, Kp,uu
or unbound brain-to-plasma, and 1,455 for in situ brain perfusion or brain/plasma ratio.
That is a screening load comparable to work already done on the nutrition review.

B3DB has also grown since publication, from 7,807 to 7,982, via a 175-compound external
set (`B3DB_classification_external.tsv`, 150 of them DrugBank-sourced, only 11 overlapping
the main table by InChI). The maintainers accept contributions, which is both a risk of
being absorbed and an opportunity to contribute back.

## 3. The novelty problem

This is the finding that should change the plan. BBB contamination analysis is an active
2025 to 2026 area, and several of the moves this project was going to make are published.

- **Koleiev et al., *J. Chem. Inf. Model.* 2026, 66(14), 8045-8058**, doi
  10.1021/acs.jcim.6c00819. Audits reproducibility, data leakage and overfitting across
  all 22 TDC ADMET leaderboards, `bbb_martins` included. Leakage there means train/test
  overlap by Morgan Tanimoto plus one pretraining-corpus check, and test-set tuning. It
  uses **no temporal split and no per-measurement provenance**, and it does not address
  deployed public tools against the reference data used to score them. Its own
  recommendation is "better public ADMET benchmarks based on the hidden test sets, strict
  data set versioning".
- **MechBBB**, *Pharmaceuticals* 2026, 19(10), 1524. Builds a "strict" B3DB external set
  of 4,080 compounds by dropping anything sharing an InChIKey or Murcko scaffold with
  BBBP, then evaluates without retraining. **This is structural decontamination for BBB,
  already published.**
- A multi-task hERG/BBB paper reports 279 of B3DB's 1,058 logBB compounds (26.4%) also
  appear in the hERG set, and argues scaffold-split tests stay non-independent.
- **OpenADMET/challenge-data-checker** is an existing open-source tool that screens
  train/test splits for chemical leakage on SMILES, InChIKey and stereoisomers.
- A secondary write-up claims up to 94.8% of MoleculeNet BBBP was already in a training
  set in one external validation, and that post-decontamination subsets resolved only
  0.075 to 0.080 ROC-AUC. **Unverified**: the primary source was not located and a
  follow-up search failed. If true it is close to this project's intended headline result,
  and it must be tracked down before any commitment.
- Time-split validation itself is not novel. Sheridan, *J. Chem. Inf. Model.* 2013,
  originated it; Kearnes (arXiv:2009.00707) cautions that temporal splits are not
  equivalent to prospective validation.

### What survives

Narrower than the plan assumed, but real:

1. **Dates rather than structure.** Every published BBB decontamination works by
   structural overlap against a known training set. That is unavailable for a tool that
   does not disclose its training data, and the tools practitioners actually use are
   exactly those. Publication date is the only lever that works on a closed tool.
2. **Deployed tools, not leaderboard models.** The audits above test re-trained research
   models on benchmark splits. Nobody has audited SwissADME/BOILED-Egg, pkCSM or
   ADMETlab 3.0, which is what a screening pipeline actually calls. Searching found no
   disclosed BBB training set for any of the three, which is itself the finding that makes
   the temporal approach necessary.
3. **The applicability-domain link**, which is the existing paper and is not in this
   literature at all.

### What this costs

The pitch is no longer "nobody has looked at contamination in BBB models". It is "everyone
decontaminating by structure cannot touch the closed tools the field deploys, and dates
can". That is defensible and timely, and Koleiev et al. can be cited as the field asking
for exactly this. It is also a smaller claim than the plan was written around, in an area
that is filling up fast. Moving quickly and preprinting early matters more than it did.

## Recommended revisions to the plan

- Reframe the benchmark around **temporal provenance against closed deployed tools**, and
  drop any claim to novelty in contamination-detection generally.
- Cite Koleiev et al. and MechBBB as motivation rather than competition.
- Verify the 94.8% BBBP claim before committing. It is the single finding that could make
  the headline result redundant.
- Keep the curation target modest. A few hundred genuinely post-freeze compounds is enough
  to demonstrate the method, and the accrual data says that is achievable.
