# Applicability domain of blood–brain barrier predictors in Alzheimer's target chemical space: a methods audit and domain-constrained design

**Shreyan Kancharla¹**

¹ Davidson College, Davidson, North Carolina, USA

Shreyan Kancharla — ORCID [0009-0009-8654-110X](https://orcid.org/0009-0009-8654-110X)
(corresponding author, shkancharla@davidson.edu)

**Pre-registered** on OSF Registries, 2026-11-19, DOI
[10.17605/OSF.IO/UQR62](https://doi.org/10.17605/OSF.IO/UQR62), against commit
`134ab60`. Analysis code, decision log, literature search and all results:
<https://github.com/shreyansk6-stack/bbb-domain-alzheimers>

> **DRAFT — formatted for *ADMET and DMPK*.** Article type Original scientific
> paper. This journal charges a 1,500 EUR administrative fee for submissions that do
> not comply with its guidelines, so its rules are enforced by the gate rather than
> by eye: a structured abstract of at most 250 words under its four sub-headings, at
> most six semicolon-separated keywords none of which appears in the title, and a
> running title of at most five words. Numbers are final and traceable to `results/`.
> Every reference DOI was verified against Crossref on 2026-11-21.
> **Two steps remain before upload**: the reference list must be converted to the
> journal's numbered style, and the text must be poured into the mandatory Word
> template. Both are handled by the build, not by hand.
>
> **No passages are left for author input.** This is a single-author paper as of
> 2026-11-25; the contributions statement and declarations reflect that.
> Delete this note before submitting.

---

## Abstract

**Background and purpose:** Alzheimer's virtual-screening pipelines filter target
hits through off-the-shelf blood–brain barrier (BBB) permeability predictors.
Published applicability-domain (AD) coverage for those models is computed on held-
out splits of their own training distribution, where high coverage is near-
guaranteed, not on the chemistry the filter is deployed on. We asked whether such a
filter is applied inside its own domain, and what a naive measurement gets wrong.
**Experimental approach:** We pre-registered a three-arm audit of whether a B3DB-
trained BBB classifier degrades on compounds structurally proximal to
acetylcholinesterase chemistry, against controls matched on size, class balance and
physicochemical properties. The primary endpoint was ΔROC-AUC against a registered
support threshold of 0.06. The confirmatory script was SHA-256 gated to run once,
with label-permutation validation standing in for blinding. **Key results:** About
half of the apparent domain effect is physicochemical confounding: an unmatched
control gives +0.055, and property matching halves it to +0.028, 95% CI [−0.016,
+0.075]. Against a minimum detectable effect of 0.061 the primary endpoint is
inconclusive. BACE1 cannot be audited at all, only 89 labelled compounds lying
within Tanimoto 0.35. No public BBB tool can be evaluated without contamination.
Standard AD definitions select largely disjoint compounds, overlapping at Jaccard
0.13–0.14. **Conclusion:** Domain audits run without property-matched controls
overstate the effect by roughly a factor of two. Degradation here is bounded below
about 0.06 AUC rather than excluded, and the limits of public data, not the size of
the effect, are what currently prevent these filters from being validated.

**Keywords:** Cheminformatics; Confounding; Model validation; Pre-registration;
QSAR; Virtual screening

**Running title:** Applicability domain of BBB predictors

---

## 1. Introduction

### 1.1 Brain-penetration filters in Alzheimer's screening pipelines

Alzheimer's disease has no disease-modifying small-molecule therapy, and the
computational pipelines that search for one share a common two-stage shape.
Compounds are first ranked for predicted activity against a target — most often
BACE1 or acetylcholinesterase — and the surviving hits are then filtered for
predicted brain penetration using a published blood–brain barrier model. Screens of
this form now routinely operate at scale; one 2026 study screened approximately 117
million compounds through such a cascade [1].

The two targets are not interchangeable, and the difference between them shapes
what can be established about either. Acetylcholinesterase inhibition is the older,
symptomatic approach, and it has produced approved drugs: donepezil, rivastigmine
and galantamine are marketed CNS agents. BACE1 inhibition is the disease-modifying
approach, aimed at reducing amyloid-β production; it has produced no approved drug,
and its most advanced candidate failed in Phase 3 trials in both mild-to-moderate
and prodromal disease [2,3]. That asymmetry propagates directly
into the data available for auditing a BBB model, because compounds with measured
human brain penetration are disproportionately approved drugs. AChE chemistry is
therefore represented in BBB reference sets in a way BACE1 chemistry is not, and
§3.2 reports the consequence: for BACE1 the audit cannot be performed at all.

The first stage is the object of intense methodological scrutiny. The second is
treated as a commodity: a model is selected, applied, and its output used as a gate
that decides which compounds advance. A compound filtered out at this stage is not
examined again.

That treatment rests on an assumption that is rarely examined — that the BBB model's
predictions are valid for the compounds it is being applied to. There is structural
reason to doubt it. BBB training data are literature compilations weighted toward
approved drugs and known CNS-active agents, assembled because those are the
compounds for which human or rodent brain-penetration data exist. B3DB [4] — the standard public set, and the one used here — was compiled from 50
published sources. Target inhibitor series are something else entirely: the product
of iterative medicinal-chemistry optimisation around a small number of scaffolds, selected for potency against one
protein, with no selection pressure toward resembling a marketed drug. There is no
reason for the two distributions to coincide, and considerable reason to expect they
do not.

Quantifying that gap is what the applicability domain exists to do. A model's domain
is the region of chemical space in which its predictions can be trusted, and a
prediction made outside it is an extrapolation whose error is unbounded by anything
the model has seen. The concept is well established, with regulatory standing in the
OECD validation principles for (Q)SAR models [5].

### 1.2 What the applicability-domain literature already establishes

The applicability domain is not an unexamined convenience of the field. It has been
an active methodological research area for two decades, and the audit reported here
is positioned against that literature rather than against its absence.

The problem was formalised by ECVAM Workshop 52 [6] and by
Jaworska et al. [7], which surveyed descriptor-space projection methods for
estimating the domain; it acquired regulatory standing as the third OECD validation
principle [5], and is treated as a required component of model development in
the field's best-practice statements [8] and practitioner reviews
[9]. Methods have continued to proliferate since, including
kNN-based domain rules [10] and reliability mapping across
chemical space [11].

Two distinctions in that literature matter for what follows. The first is
taxonomic. Mathea et al. [12] and Klingspohn et al. [13] separate domain measures
into **novelty detection**, which uses only the descriptor space and asks whether a
compound is unusual relative to the training objects, and **confidence estimation**,
which uses the trained model's own output to estimate the probability that a given
prediction is wrong. All four domain definitions assessed in this study
(§2.2, §3.5) are novelty detection. We assess no confidence-estimation measure, a
limitation returned to in §4.4.

The second is that domain definitions have already been compared with one another, and
found to behave differently. Sahigara et al. [14] implemented several
descriptor-based approaches on shared datasets and reported that they differ in how
many test compounds each excludes, with threshold choice driving much of the
difference; Rakhimbekova et al. [15] benchmarked domain definitions systematically
for reaction-property models. Most directly relevant here, Klingspohn et al. [13]
benchmarked domain measures for **binary classification** models across six
classifiers and ten datasets using AUC ROC as the criterion, and reached two
conclusions this study must be read against: class probability estimates consistently
outperformed novelty detection at separating reliable from unreliable predictions,
and the benefit of imposing a domain at all was largest for problems of intermediate
difficulty, in the range AUC ROC 0.7 to 0.9. A parallel line of work reaches
compatible conclusions for regression, where machine-learning reliability scores can
outperform similarity to the training set [16], and where conformal
prediction supplies a domain-like guarantee with an interpretable error rate instead
of a similarity threshold [17].

The single-parameter form of domain membership used here has a specific pedigree and
a known weakness. Sheridan et al. [18] established that similarity to the nearest
training compound is a useful discriminator of prediction accuracy; Sheridan [19]
then showed that similarity used alone is substantially weaker than three parameters
used jointly. A domain defined on nearest-neighbour similarity, as ours is, is by this
literature's own account the weak version of the available instrument.

Finally, the fragmentation of the concept is itself an established finding rather than
an observation of ours. Hanser et al. [20] argues that the available techniques rest
on materially different definitions of what a domain is, that this "confuses the end
users", and that it makes comparison of the domain across models "almost impossible",
and proposes a three-level framework separating confidence at the model, prediction
and decision levels. More recently, Mora et al. [21] applied error-analysis
workflows to five published QSAR models and found that predictions wrongly tagged as
reliable concentrate in the subspaces with the highest error rates, concluding that
"the actual reliability measures of model predictions are often unreliable" and
calling for guidelines under which any selected domain method is "rigorously validated
to demonstrate its suitability for the model space over which it is applied".

That last requirement is the one this paper takes up. It has not been met for the
blood-brain barrier filters used in Alzheimer's screening: the domain methods those
pipelines rely on have not been validated over the target-directed chemistry they are
applied to. What this study adds to the literature above is therefore not the
observation that domain definitions differ, which is Hanser's, nor that domain
membership can come apart from reliability, which is Mora's and Klingspohn's, but a
measurement of both against deployment chemistry rather than against a held-out split,
together with a decomposition separating domain effects from physicochemical ones.

### 1.3 How domain coverage is reported in practice

In practice, however, AD coverage is almost always computed on the model's own
held-out test set — and a held-out split is drawn from the training distribution, so
high coverage follows by construction rather than by evidence. Three 2026 reports
illustrate the pattern: 93.9% coverage on a 212-compound internal test set and 94.8%
on an internal B3DB split, both from one group [22,23], and
"complete structural coverage" from another [24]. Each figure is
correct and none is informative about deployment, because none measures coverage
against the target-directed chemistry on which the filter is actually used. We note
that these are three reports from two groups, not three independent
confirmations.

The question is sharpened by a result that cuts against the intuitive expectation.
A 2026 QSAR ADMET study reported a 0.32–0.39 AUC generalisation gap while its own
applicability-domain analysis showed complete structural coverage [24] — domain membership and predictive reliability came apart. If that
generalises, structural domain distance may not predict BBB prediction error at all,
and we pre-specified a null result as a publishable outcome for that reason.

A systematic Europe PMC search (2026-11-16; five queries, 35 unique candidate
records, all abstracts read, four near neighbours read in full; recorded in
`docs/literature-search.md`) found the specific question unclaimed: no study measures
BBB-model domain coverage against target inhibitor chemistry, and none measures BBB
prediction error as a function of distance from it.

### 1.4 This study

This paper reports a pre-registered audit of that question. We ask three things: how
much Alzheimer's target chemistry falls outside a BBB model's applicability domain;
whether prediction error measurably increases on the chemistry that lies inside it
but far from the training distribution; and whether the comparison can be made at
all with the public data available.

We state the outcome at the outset. The primary endpoint is **inconclusive** — the
study was powered for a moderate effect and observed a smaller one. Its contribution
lies in what the surrounding analyses establish: that roughly half of a naively
measured domain effect is physicochemical confounding; that for BACE1 the question
cannot be asked at all for want of ground truth; that no off-the-shelf BBB tool can
be independently evaluated, because the available tools are trained on the only
available public ground truth; and that the standard applicability-domain methods,
already known to rest on incompatible definitions [20], select
compound sets that barely overlap when measured.

---

## 2. Methods

Full detail, including every decision and its rejected alternatives, is in
`docs/preregistration.md` and `docs/decisions.md`. This section summarises; nothing
here departs from the registration except where explicitly flagged as a deviation or
amendment.

### 2.1 Data

**BBB labels.** B3DB classification dataset [4], fetched 2026-11-14,
CC0. Structures were deduplicated on the first block of the InChIKey — connectivity
only, dropping stereochemical and protonation layers — because deduplication on
canonical SMILES finds no duplicates in B3DB while the 2D Morgan fingerprints used
here cannot distinguish the stereoisomers it preserves. 7,805 records reduced to
4,022 skeletons, of which 130 carried contradictory BBB+/BBB− labels and were
excluded as unusable ground truth, retained only for structural geometry. **Labelled
reference set: 3,892 compounds (2,472 BBB+, 1,420 BBB−).**

**Target actives.** ChEMBL_37 ([25]; released 2026-05-01, CC BY-SA
3.0) queried 2026-11-16 for human BACE1 (CHEMBL4822) and human AChE (CHEMBL220). Inclusion fixed in advance:
IC50 or Ki, standard relation "=", no data-validity comment, units nM, assay type B,
**assay confidence score 9**, replicates aggregated by median pChEMBL, threshold
pChEMBL ≥ 6. Yield: **5,157 BACE1 actives, 2,391 AChE actives.**

The confidence-score filter is the one that does work. Score-9 assays for these
targets are 100% *Homo sapiens*, while score-8 assays have assay organism
unspecified or non-human — material for AChE, where *Electrophorus* and *Torpedo*
enzyme assays are common and have different inhibitor SAR. Four other filters
(relation, validity comment, units, organism) are asserted in code but verified to
be no-ops in ChEMBL_37 for these targets; we record this so they are not mistaken
for the filters that mattered.

Potency enters only through set membership; no potency value enters any model or
endpoint. The known disagreement over pooling IC50 with Ki [26,27] therefore does not govern this study, and we test rather
than assert it: across ten curation variants the headline out-of-domain fraction
spans 81.8–89.4% for BACE1 and 21.7–36.4% for AChE, leaving at least a
45-percentage-point contrast in every case.

No data were refetched after registration.

### 2.2 Domain definition

Primary: **maximum Tanimoto similarity ≥ 0.35** to the target active set, on Morgan
fingerprints (radius 2, 2048 bits; [28]). The cutoff was fixed before the resulting class
counts were known.

For readers not used to reading these values: 0.35 on ECFP4 is a permissive bar. A
pair at that similarity shares appreciable substructure — typically a ring system or
a common pharmacophore arm — but is not an analogue; close analogues of one another
sit far higher. Calling a compound "in domain" at 0.35 is therefore a weak claim,
and a deliberately generous one: it makes the in-domain set larger and the
out-of-domain percentages in §3.1 *lower* than a stricter definition would give.

A looser cutoff of 0.30 would have yielded better power and was
explicitly declined, with the reasoning recorded, on the grounds that Tanimoto 0.30
on Morgan fingerprints is a weak claim of chemical similarity and that buying power
by loosening the definition of "in domain" would undercut the study's own argument.

Pre-specified alternatives, reported whatever they showed: Bemis–Murcko scaffold
membership [29], Mahalanobis distance and leverage over an
11-descriptor space (§3.5).

### 2.3 Design

Three arms on the single labelled set:

- **Arm A, proximal holdout.** Every labelled compound within Tanimoto 0.35 of AChE
  chemistry is removed from training (n = 492; 366 BBB+, 126 BBB−); the model trains
  on the remainder and is evaluated on the held-out proximal set.
- **Arm B, size- and class-matched random holdout.** Equal size and class balance,
  drawn at random, 200 independent draws.
- **Arm C, property-matched holdout.** As B, but drawn by propensity matching on
  molecular weight, cLogP and TPSA; 200 draws. **Arm C governs.**

Training-set size is identical across arms (3,400) by construction. Arm C exists
because arms A and B share a confound: if proximal compounds differ systematically
in bulk properties, a performance drop could reflect molecular character rather than
domain novelty. Propensity matching draws each control from the five nearest
same-class neighbours in propensity score, so repeated draws form a distribution
rather than one deterministic set. Arm B draws from the whole labelled set,
following the registered wording, so a fraction of each arm-B holdout is itself
proximal (13.3% realised); this dilutes the contrast and is the conservative
reading.

**Manipulation check**, registered: |SMD| < 0.1 on all three covariates for arm C, or
the comparison is reported as confounded rather than accepted.

### 2.4 Models

1. **ECFP4 random forest** (500 trees), Morgan radius 2, 2048 bits. **Primary.**
2. **Gradient boosting on curated 2D descriptors.** Secondary. *Deviation:* the
   registration specifies Mordred; Mordred is not a dependency of this project and
   is unmaintained against current Python and numpy, so RDKit's 2D descriptor set
   was substituted. Curation is unsupervised and label-free (non-finite, then
   zero-variance, then one of each pair with |r| > 0.95, in fixed column order),
   retaining 173 of 210 descriptors. Declared in `docs/decisions.md`.
3. **An off-the-shelf published BBB tool.** **Dropped**; see §3.7.

Hyperparameters were selected by 3-fold cross-validated grid search inside arm A's
training partition only and shared across arms, since an identical configuration
cannot produce a between-arm difference. Selected: `max_features = 0.03`,
`class_weight = None`, inner CV AUC 0.887.

Probabilities were calibrated by per-fold Platt scaling with fold models averaged.
Decision thresholds were chosen by maximising MCC on held-out training-fold
predictions within each arm's own training partition, never on its evaluation set.

Fingerprints and descriptors were computed with RDKit [30]; all models were fitted with
scikit-learn [31].

**ROC-AUC is computed on the uncalibrated score.** Platt scaling is monotone in
expectation but can fit a negative slope when there is no signal, inverting the
ranking and reflecting AUC about 0.5. We observed this during label-permuted
validation and corrected it before any real-label run.

### 2.5 Endpoints and decision rules

Primary: **ΔROC-AUC = AUC(arm C) − AUC(arm A)** [32], positive
meaning worse on proximal
chemistry. Interval estimation pairs a class-stratified bootstrap of the proximal
AUC (2,000 resamples) with a randomly drawn control AUC, carrying both the proximal
arm's sampling error and the controls' draw-to-draw variability.

Registered decision rules, evaluated by the analysis script and printed as a
verdict:

| verdict | condition |
| --- | --- |
| support | ΔAUC ≥ 0.06 **and** 95% CI excludes zero |
| refutation | 95% CI contained entirely within ±0.03 |
| inconclusive | anything else |

No tail probability is reported. A one-sided quantity comparing the proximal AUC
against the control *draw* distribution was implemented, tested on permuted data,
found to return 0.010 and 0.005 on data containing no signal, and discarded: it
ignores the proximal arm's sampling error (~0.027), which dominates.

Power: simulation at 366 versus 126 gives SE(AUC) = 0.016 at a true AUC of 0.90 and
a **minimum detectable ΔAUC of 0.061** at 80% power, two-sided α = 0.05. A
pre-specified sufficiency criterion — ≥200 compounds with ≥50 per class — determines
whether a target is analysable at all.

### 2.6 Pre-registration and validation of the analysis

Analyst blinding is unavailable in a single-analyst computational study, so a
functional equivalent was implemented. The pipeline was written and validated
entirely on **label-permuted data** before any real-label run: across eight
independent permutations of 200 draws each, the primary endpoint returned mean ΔAUC
+0.0075 (sd 0.0317, t = +0.67), with all eight intervals covering zero. Two further
null checks confirmed the harness is unbiased rather than lucky
(`results/harness_validation.txt`).

**The ordering constraint is enforced by code, not asserted.** The real-label mode
refuses to execute unless a registration identifier is supplied, at least six
permuted runs are on record, those runs are pinned to a SHA-256 hash of the current
analysis code, and their mean ΔAUC falls within ±0.02 of zero. Editing the pipeline
re-locks it.

This procedure changed the analysis before any real label was seen: it surfaced the
calibration sign inversion (§2.4) and the invalid tail probability (§2.5). Both were
corrected in advance.

---

## 3. Results

### 3.1 The coverage gap

Against the labelled B3DB reference, **81.8–89.4% of BACE1 actives and 21.7–36.4% of
AChE actives fall outside the applicability domain** at Tanimoto 0.35, across all
ten curation variants.

**The gap between the two targets is not noise.** AChE inhibition has produced
marketed CNS drugs, which by construction appear in a reference set assembled from
compounds with measured brain penetration; BACE1 inhibition has produced none. The
target a BBB model can best assess is thus the one whose chemistry is already best
characterised, and the one that least needs new chemistry proposed for it.

**Figure 1a** shows the two distributions directly: the bulk of both sets sits below
the 0.35 cutoff, and only 12.6% of the labelled BBB reference (492 compounds) is
close enough to any AChE active to serve as a proximal holdout.

Published AD coverage for BBB models, computed on internal test splits, is 93.9%,
94.8% and "complete". The contrast is the paper's starting point: coverage measured
on the training distribution is not coverage measured where the model is used.

### 3.2 BACE1 cannot be audited

Only **89** labelled B3DB compounds fall within Tanimoto 0.35 of BACE1 chemistry (60
BBB+, 29 BBB−), failing the pre-specified sufficiency criterion on both the total
and the minority class. Simulated minimum detectable ΔAUC at that size is 0.136.

BACE1 was therefore declared unmeasurable **in advance** rather than reported as a
failure afterwards. The consequence is not about our study: **BBB filters applied to
BACE1 screening hits in the published literature cannot be validated against
existing public data.** The ground truth does not exist in sufficient quantity.

### 3.3 Primary endpoint: inconclusive

| arm | n | AUC | ΔAUC vs proximal | 95% CI |
| --- | --- | --- | --- | --- |
| A proximal | 492 | 0.8352 | — | [0.7977, 0.8714]† |
| C property-matched | 492 | 0.8636 | **+0.0284** | **[−0.0164, +0.0749]** |
| B random | 492 | 0.8905 | +0.0553 | [+0.0071, +0.1005] |

† bootstrap CI on the proximal AUC itself.

**Figure 2** places this estimate alongside every other ΔAUC comparison in the
study — both control arms, the cutoff sensitivity, the four domain definitions and
the secondary model — against the pre-registered support threshold and refutation
band. No comparison resolves the effect.

**Verdict: INCONCLUSIVE.** ΔAUC is neither ≥ 0.06 with an interval excluding zero,
nor contained within ±0.03. Against a minimum detectable effect of 0.061 and a point
estimate of 0.028, this study cannot resolve an effect of the size it observes.

This must be read as **"no degradation larger than approximately 0.06 AUC"**. It is
not evidence of no degradation.

**Against the classification-domain literature, the bound is informative.**
Klingspohn et al. [13] report that the benefit of imposing an applicability domain
on a binary classifier is largest for problems of intermediate difficulty, in the
range AUC ROC 0.7 to 0.9. All three arms here sit inside that band (0.8352, 0.8636,
0.8905), so this is the regime in which domain restriction is expected to matter most,
and the degradation measured is nonetheless bounded below approximately 0.06 AUC. The
two quantities are not the same: that benchmark asks whether restricting predictions
to the domain improves reliability discrimination, whereas this study asks whether
discrimination degrades on a target-proximal subpopulation against matched controls.
They are close enough that a bounded effect here is evidence about where the
reliability signal lies, and it points the same way as that benchmark's main result,
which is that novelty-detection measures of the kind used here separate reliable from
unreliable predictions less well than a classifier's own class-probability estimates.

### 3.4 Half the apparent effect is physicochemical confounding

The two control arms disagree, and the registration specified in advance that arm C
governs and that the gap between arms be reported as the magnitude of the confound.

Against the **unmatched** control the gap is +0.0553 with an interval excluding
zero. Against the **property-matched** control it is +0.0284 with an interval
covering zero. **Approximately 49% of the apparent degradation is molecular-property
difference rather than domain novelty.**

Match quality confirms the mechanism:

| arm | SMD MW | SMD cLogP | SMD TPSA |
| --- | --- | --- | --- |
| B random | −0.02 | −0.35 | +0.28 |
| C property-matched | −0.07 | −0.03 | −0.04 |

Arm C passes the registered |SMD| < 0.1 criterion on all three; arm B inherits the
confound.

**This is the paper's most directly actionable result.** A study comparing
target-proximal compounds against an unmatched random holdout would report a
significant degradation, roughly half of which is molecular weight, lipophilicity
and polarity.

> **Correction to the registration.** The pre-registration describes proximal
> compounds as "larger and more lipophilic", a figure carried over from BACE1. For
> AChE this is half wrong. Measured: MW 345.3 ± 96.2 proximal versus 355.8 ± 168.7
> distal (**SMD −0.08** — not larger); cLogP 3.28 ± 1.66 versus 2.43 ± 2.14 (+0.44);
> TPSA 56.1 ± 34.6 versus 78.1 ± 63.5 (−0.43). AChE-proximal compounds are more
> lipophilic and distinctly less polar, but not larger.

### 3.5 Standard domain definitions do not agree

| definition | n | ΔAUC | 95% CI | matching |
| --- | --- | --- | --- | --- |
| A nearest-neighbour Tanimoto | 492 | +0.0284 | [−0.0164, +0.0749] | **passes** |
| B Bemis–Murcko scaffold | 547 | −0.0064 | [−0.0460, +0.0365] | fails |
| C Mahalanobis | 492 | +0.0319 | [−0.0138, +0.0746] | fails |
| D leverage | 492 | +0.0306 | [−0.0140, +0.0746] | fails |

**Figure 3** gives the pairwise overlaps. No two definitions agree above a Jaccard of
0.15 except C and D, which agree exactly (1.000) for the algebraic reason set out
below; scaffold membership and the descriptor-distance definitions are very nearly
disjoint (0.010).

Definitions C and D take the 492 closest compounds, holding holdout size — and
therefore the minimum detectable effect — constant, so differences reflect *which*
compounds are selected rather than how many.

**The conclusion is robust.** Every interval covers zero; no alternative definition
converts the verdict into an effect.

**The definitions are not, and the disagreement is now quantified.** That competing
domain definitions rest on materially different conceptions of what a domain is, and
that this obstructs comparison across models, is argued by Hanser et al. [20]; that
different descriptor-based approaches exclude different numbers of test compounds was
shown by Sahigara et al. [14]. Neither reports how far the selected compound sets
themselves diverge. On this deployment-relevant set they barely intersect. Jaccard
overlap with the primary definition is **0.13–0.14**: scaffold membership recovers
26.4% of the primary proximal set, descriptor distance 23.2%. Three methods that each claim to identify "compounds
inside the applicability domain" select largely disjoint molecules. Two papers using
different standard AD methods on the same model and dataset would be describing
different chemistry.

**Two of the three are one, and necessarily so.** Definitions C and D select
identical sets: 492 of 492, correlation 1.000. This is not a property of our data but
a standard identity reproducing itself. For a model with an intercept, the leverage of
an observation and its squared Mahalanobis distance from the covariate centroid are
related by h = 1/n + D²/(n − 1) [33,34],
so the two rank compounds identically and any threshold on one is a threshold on the
other. Exact agreement was the only admissible outcome, and anything else would have
indicated an implementation error; we therefore report this comparison as a positive
control on the domain-definition code rather than as a result.

What is worth reporting is the practice rather than the mathematics. Leverage and
Mahalanobis distance are routinely presented as separate, independently selectable
domain definitions, and a study applying both reads as having checked its coverage two
ways. It has checked it once. Counting them separately inflates the apparent
concordance among domain methods, since one of the pairwise agreements contributing to
any such tally is an identity. We accordingly report two alternative definitions here,
not three.

All three alternatives fail the registered |SMD| < 0.1 matching criterion, so their
ΔAUC values are reported as confounded. For C and D the failure is **structural**:
proximity is defined by distance in a descriptor space containing MW, cLogP and
TPSA, so the definition selects compounds extreme in exactly the covariates the
control must match on, and no adequately matched pool exists. Any study defining its
domain on physicochemical descriptors and then property-matching its controls faces
the same circularity.

### 3.6 Secondary hypothesis and secondary model

**H2 (effect increases with cutoff strictness) is not supported.** The pattern is
non-monotonic and the largest effect is at the *loosest* cutoff.

| cutoff | n | train | ΔAUC | 95% CI |
| --- | --- | --- | --- | --- |
| 0.30 | 1066 | 2826 | +0.0672 | [+0.0354, +0.0985] |
| 0.35 | 492 | 3400 | +0.0284 | [−0.0164, +0.0749] |
| 0.40 | 224 | 3668 | +0.0436 | [−0.0172, +0.1058] |

**We report explicitly that the 0.30 comparison would have produced a SUPPORT
verdict had 0.30 been the registered primary cutoff.** It was declined in advance,
on chemical grounds, with the reasoning recorded, before these counts existed. Three
things differ at 0.30 besides strictness: n doubles so the minimum detectable effect
falls to 0.041; the training set shrinks, weakening every arm; and Tanimoto 0.30 is a
weak similarity claim. The comparison is better powered and simultaneously measures
something less meaningful.

H2 is additionally confounded: changing the cutoff changes training-set size, so the
*trend* across cutoffs conflates domain strictness with training data volume. **H2 as
registered could not have answered its own question.**

**Secondary model.** Descriptor gradient boosting gives ΔAUC **+0.0547, 95% CI
[+0.0075, +0.1030]** — an interval excluding zero, with matching passing
(−0.07/−0.04/−0.04). By the registered rules this is nonetheless **also
inconclusive**, falling short of the 0.06 support threshold. The two models agree on
verdict and on sign and differ only on whether the interval clears zero. Two
unrelated molecular representations pointing the same way is the honest counterweight
to the primary null: the effect is probably real, probably small, and not resolvable
at this sample size.

### 3.7 No off-the-shelf tool can be evaluated without contamination

Model 3 is dropped. The registration permits this if none can be executed
reproducibly with a recorded version, requires the omission be reported, and forbids
substituting a tool chosen after seeing results.

Practically, nothing installs reproducibly: B3clf directs users to clone a
repository and build a Python 3.7 conda environment (a clone is not a recorded
version); LightBBB is a web server with no package.

Structurally — and this is dispositive — **B3clf is trained on B3DB**, which is this
study's entire labelled reference set. Every compound in the proximal holdout is
plausibly in its training data, so its predictions there would be partly recall,
biased toward making BBB filters look good. This is not one tool's quirk: B3DB was
compiled from 50 published sources, the same literature pool any public BBB model
draws on. **There is no public BBB predictor evaluable against B3DB without
contamination, and no uncontaminated public ground truth to use instead.**

### 3.8 Calibration degrades where discrimination does not

| metric | arm A proximal | arm C matched |
| --- | --- | --- |
| ROC-AUC | 0.8352 | 0.8636 |
| MCC | 0.4963 | 0.5189 |
| balanced accuracy | 0.7754 | 0.7783 |
| Brier | 0.1449 | 0.1283 |
| **ECE** | **0.0971** | **0.0601** |

Expected calibration error is ~60% worse on proximal chemistry while discrimination
barely moves. For a filter applied at a fixed probability threshold — which is how
BBB models are used in screening — miscalibration is the failure mode that bites,
and it is invisible to AUC. Secondary, no decision rule, no p-value.

### 3.9 Domain-constrained design (summary; full treatment in S1)

Exploratory, and reported in full in Supplementary Information S1. A fixed catalogue
of ten single medicinal-chemistry transformations was applied to the 2,391 curated
AChE actives, with no generative model and deliberately no activity prediction —
predicting activity on novel chemistry without auditing that model's own domain is
the error this paper documents. 40,534 raw products reduce to 905 after validity,
scaffold retention, a property window (MW ≤ 450, cLogP 1–4, TPSA ≤ 90, following
CNS-exposure precedent; [35,36]), PAINS [37], Ertl SA ≤ 4.0 [38], in-domain membership
and predicted BBB+, and to **793 with no exact structure match in ChEMBL or PubChem
as of 2026-11-21**, spanning 177 parents and 95 scaffolds.

Three observations carry into the discussion. **The output is mostly minimal
perturbation**: 93% of the surviving set is a single aromatic fluorination or
chlorination, which is optimisation chemistry performed against assay feedback
rather than hypothesis-generating design. **Ranking trades depth-in-domain for
diversity**: the reported set spans 20 scaffolds but sits at maximum Tanimoto
0.351–0.483 against a 0.35 cutoff, where the superseded rule returned 0.672–0.818
across 6 scaffolds. And **structural liabilities survive a PAINS filter**: 200 of
the 793, and 7 of the reported 20, carry a BRENK alert inherited from their parent
ChEMBL actives — including an aryl thiosulfonate, a thiol-reactive electrophile —
while PAINS, which the pipeline applies, matches none of them.

**Figure 4** shows the six most synthetically accessible survivors beside the parent
compounds they derive from, with the changed atom highlighted; it is the clearest
view of how small these edits are.

These are compounds on which a BBB prediction can be defended. They are not
predicted to be active, no activity model was applied, and none has been
synthesised or assayed.

---

## 4. Discussion

### 4.1 What this study does and does not establish

It does not establish that BBB predictors fail on target-proximal chemistry. The
primary endpoint is inconclusive and the honest statement is bounded: no degradation
larger than approximately 0.06 AUC. A study powered for the effect sizes reported in
comparable work — R² 0.641 versus 0.164 for in- versus out-of-domain logBB
[22], AUC gaps of 0.32–0.39 [24] — would have
detected those easily. We detected nothing of that magnitude, which is itself
informative about effect size in this setting. It is informative against the
classification-domain literature as well: the largest benefit from imposing a domain
on a binary classifier is reported at AUC ROC 0.7 to 0.9 [13], and
all three arms here fall inside that band (§3.3).

What it establishes is a set of constraints on the question:

1. **Half of a naive domain effect is physicochemical confounding** (§3.4).
2. **BACE1 is unmeasurable with public data** (§3.2).
3. **The tools cannot be independently validated** (§3.7).
4. **Competing domain definitions select barely overlapping compound sets** (§3.5).
   That they rest on incompatible definitions is Hanser et al.'s [20] argument; the
   measurement of how far apart they fall in practice is new here.

Findings 2, 3 and 4 share a structure: the public data cannot support the validation
claims routinely made of it. The field's BBB models and the field's only public BBB
ground truth come from one literature pool; the chemistry those models are deployed
on is largely outside their domain; and the instrument used to assess that is not
one instrument but several that disagree.

### 4.2 Implications for practice

**Match your controls.** Comparing a structurally defined subset against an unmatched
random holdout overstates domain effects roughly twofold in our data.

**State your AD method and expect it to matter.** Reporting "within the applicability
domain" without naming the method is uninformative when standard methods overlap at
Jaccard 0.13. Leverage and Mahalanobis distance over the same descriptor space are
not independent checks.

**Report calibration, not only discrimination.** A filter whose AUC holds but whose
ECE degrades by 60% out of domain still misassigns compounds at the threshold.

**Treat a BBB filter on BACE1-like chemistry as unvalidated.** Not as wrong — as
unvalidated, because the public data to validate it does not exist.

### 4.3 Pre-registration caught analytic flexibility; it did not catch internal inconsistency

Registration and the permuted-label harness worked as intended. Two genuine defects
were caught before any real label was seen: Platt calibration fitting a negative
slope on signal-free data, inverting model ranking; and a tail probability that
returned 0.010 and 0.005 on data containing no signal. The code-enforced gate made
the ordering verifiable rather than asserted.

Registration did **not** prevent three internal inconsistencies in the registered
design itself, each discoverable only by execution:

1. **The A1.2 ranking rule selected against novelty.** Ranking by maximum Tanimoto
   descending maximises similarity to existing compounds, directly opposing the
   novelty filter specified in the same amendment. Its three top-ranked products were
   already in B3DB. Replaced by Amendment A2, post hoc and labelled as such, with
   output under both rules published.
2. **The novelty filter was not executable as written.** Novelty against ChEMBL and
   PubChem admits no bulk lookup, so it could never have been applied to 40,534
   products; it is feasible only on the filtered survivors.
3. **A filter forbade 40% of its own catalogue.** Scaffold retention rejects 100% of
   the four transformations that alter a ring atom — 1,516 products — before any
   chemistry is considered. We did not relax it. A labelled post hoc sensitivity
   quantifies the cost at **86 compounds** (905 → 991), because the extra products
   mostly fail the property window specified in the same amendment. **The count
   understates the cost in quality terms**: 62 of the 86 are the aromatic N-walk,
   which the chemistry review judged the single most valuable entry in the catalogue
   (lowers logP by roughly one unit, adds an acceptor, commonly reduces hERG
   liability; [39]). The filter blocked the catalogue's best transformation entirely.

Similarly, H2 conflated cutoff strictness with training-set size and could not have
answered its own question (§3.6).

These are worth reporting because pre-registration is usually discussed as a remedy
for flexible analysis. Our experience suggests a second failure mode it does not
address: a registered plan can be internally inconsistent, and specificity makes this
*more* likely, since more interacting constraints mean more opportunities for two of
them to contradict. We suggest a dry run on permuted or synthetic data as a check on
the design, not only the analysis.

### 4.4 Limitations

- **Power.** MDE 0.061 against a point estimate of 0.028. Effects of 0.01–0.03 are
  undetectable here.
- **One target.** AChE only; BACE1 failed the sufficiency criterion.
- **One labelled dataset.** B3DB is the only public set of sufficient size, which is
  also what makes the contamination problem (§3.7) unavoidable.
- **2D representations.** Morgan fingerprints and 2D descriptors; no conformational
  or 3D information, and stereochemistry is dropped at deduplication.
- **Arm B contamination.** 13.3% of each unmatched control holdout is itself
  proximal, following the registered wording. This dilutes the arm-B contrast, so the
  49% confound estimate is conservative.
- **The design component claims nothing about activity.** No activity model was
  applied and no compound was synthesised or assayed.
- **No independent medicinal-chemistry review.** The transformation catalogue and
  the curation criteria were assessed from the literature rather than by a
  practising medicinal chemist (`docs/catalogue-review.md`). The assessment rejected
  one transformation — a carboxylic-acid-to-tetrazole isostere, correct in general
  [40] but retaining the anionic charge that obstructs passive
  diffusion — reclassified another as a model diagnostic, and identified the
  absence of any hydrogen-bond-donor-reducing edit as the catalogue's largest gap —
  but it is reasoning from precedent, not bench judgement.
- **Structural alerts inherited from parents.** 200 of the 793 survivors, and 7 of
  the reported 20, carry a BRENK structural alert [41] — long aliphatic chains, Michael
  acceptors, nitro groups, aldehydes. These come from the parent ChEMBL actives, not
  from the edits. They are flagged in the output rather than removed, since removing
  them would mean adding a filter after seeing the result. Notably **PAINS, which
  filter F8 applies, matches none of them**, which is a useful caution against
  treating a PAINS pass as sufficient screening hygiene.
- **Novelty detection only.** All four domain definitions are novelty-detection
  measures in the sense of Mathea et al. [12]: each uses the descriptor space alone
  and none uses the trained model's own output. No confidence-estimation measure was
  assessed, even though Klingspohn et al. [13] report that class probability
  estimates outperform novelty detection for binary classifiers, and no conformal
  predictor was fitted [17]. An audit built on either could reach a
  different verdict; the registered design cannot speak to that.
- **A single-parameter domain metric.** The primary definition is nearest-neighbour
  Tanimoto similarity alone. Sheridan [19] showed that similarity combined with two
  further parameters discriminates prediction accuracy substantially better than
  similarity by itself, so the instrument used here is the weaker form by that result's
  own account.
- **Deviation.** RDKit descriptors substituted for Mordred (§2.4).

---

## 5. Conclusion

A pre-registered audit of BBB predictors on Alzheimer's target chemistry returns an
inconclusive primary result: no degradation larger than approximately 0.06 AUC. The
surrounding analyses are more consequential. Half of a naively measured domain effect
is physicochemical confounding; BACE1 chemistry cannot be audited with public data at
all; off-the-shelf BBB tools cannot be evaluated without contamination because they
are trained on the only available ground truth; and standard applicability-domain
methods select largely disjoint compound sets, while two of the definitions routinely
offered as independent alternatives are a single statistic. The routine practice of filtering Alzheimer's screening hits through an
off-the-shelf BBB model rests on validation that the public data cannot currently
supply.

---

## Figures

**Figure 1.** (a) Maximum Tanimoto similarity between the labelled BBB reference and
the AChE active set, in both directions, against the registered 0.35 cutoff.
(b) The registered manipulation check: property matching brings all three descriptors
inside |SMD| < 0.1, random matching does not. (`results/fig1_chemical_space.png`)

**Figure 2.** Forest plot of every ΔROC-AUC estimate in the study
(`results/fig2_forest.png`). Primary endpoint in black; the grey band is the
pre-registered refutation region (±0.03) and the dashed line the support threshold
(0.06).

**Figure 3.** Pairwise Jaccard overlap of the four applicability-domain definitions
(`results/fig3_domain_definitions.png`). C and D are identical; no other pair
exceeds 0.15.

**Figure 4.** Representative domain-constrained design products beside their parent
compounds, changed atom highlighted (`results/design_proposals.png`). The six pairs
are the six most synthetically accessible survivors, rows 1–6 of the S1.5 table.

## Supplementary material

**Supplementary material S1 to S6** (`Supplementary_material.pdf`, built from
`docs/supplementary.md`).
A single document containing:

- **S1. Domain-constrained design, full treatment.** Catalogue with per-entry
  status and the two post-enumeration review changes; the eight filters and the
  funnel; survivors by transformation; the novelty check and its caveats; the
  reported 20 with properties, HBD and BRENK alerts; the superseded ranking; and
  the structural-alert scan.
- **S2. Registration, amendments and decision log.** Amendments A1 and A2 in full,
  with a dated index of all 33 decision-log entries.
- **S3. Label-permuted validation.** Eight permutations, the summary statistics and
  the code-enforced gate.
- **S4. Curation sensitivity.** Ten variants, both targets, with the out-of-domain
  ranges the main text quotes.
- **S5. Literature search record.** Queries, counts and screening decisions.
- **S6. Scaffold-filter sensitivity.** The registered strict F6 against the post hoc
  topology relaxation, stage by stage.

**Research data — design proposals** (`design_proposals.csv`). All 793
novel survivors with SMILES, parent SMILES and ChEMBL id, transformation, scaffold,
maximum Tanimoto, predicted p(BBB+), Ertl SA, MW, cLogP, TPSA, HBD, BRENK alert and
novelty query date.

**Research data — decision log** (`decision_log.pdf`, built from
`docs/decisions.md`). The complete dated
record of every judgement call made during the study.

## Statements and Declarations

### Ethics approval and consent to participate

Not applicable. This study analysed only publicly available chemical and
bioactivity data. No human participants, human data, or animals were involved.

### Consent for publication

Not applicable.

### Data and code availability

All code, the full pre-registration with amendments, the dated decision log, the
systematic literature search record and every result file are at
<https://github.com/shreyansk6-stack/bbb-domain-alzheimers>, registered against
commit `134ab60`.

`data/` is not redistributed: ChEMBL is CC BY-SA 3.0 and share-alike would propagate
to the repository. `docs/data-manifest.sha256` pins the exact registered snapshot.
B3DB is CC0 and available from the authors' repository.

**Registration.** OSF Registries, 2026-11-19,
[10.17605/OSF.IO/UQR62](https://doi.org/10.17605/OSF.IO/UQR62). Foreknowledge
declared as "authors have observed the data, but have not performed the proposed
analyses". Amendments A1 (2026-11-19) and A2 (2026-11-21) are in
`docs/preregistration.md`; A2 is post hoc and labelled wherever reported.

### Competing interests

The author declares no competing interests.

### Funding

This research received no specific grant from any funding agency in the public,
commercial or not-for-profit sectors. No compound reported here was synthesised or
assayed; all costs were computational.

### Authors' contributions

S.K. is the sole author. S.K. conceived the study, wrote the pre-registration,
implemented the analysis, produced the figures, drafted the manuscript, and read
and approved the final version, and accepts accountability for all aspects of the
work.

The assessment of the transformation catalogue, the curation criteria and the
property window was made by the author from the published literature rather than by
a practising medicinal chemist, and is documented in full in the project repository
(`docs/catalogue-review.md`). It is reported as a limitation in §4.4.

### Acknowledgements

Not applicable.

### Use of generative AI

Claude Code (Anthropic) was used to help draft the pre-registration and this
manuscript, to run exploratory and sensitivity analyses, to write the analysis code,
to conduct the systematic literature search, and to propose ChEMBL curation
decisions together with the published basis for each. All numerical results are
produced by scripts in the repository and are reproducible from the recorded data
versions. No AI system is an author; the author directed the work, made every
judgement call recorded in the decision log, and is responsible for all decisions.

## References

[1] H. Jia, G.C. Sosso. Fast, lightweight BBB permeability predictions for molecular design. Molecular Systems Design & Engineering (2026). https://doi.org/10.1039/d6me00041j
[2] M.F. Egan, J. Kost, P.N. Tariot, P.S. Aisen, J.L. Cummings, B. Vellas, C. Sur, Y. Mukai, T. Voss, C. Furtek, E. Mahoney, L. Harper Mozley, R. Vandenberghe, Y. Mo, D. Michelson. Randomized Trial of Verubecestat for Mild-to-Moderate Alzheimer's Disease. New England Journal of Medicine 378 (2018) 1691-1703. https://doi.org/10.1056/NEJMoa1706441
[3] M.F. Egan, J. Kost, T. Voss, Y. Mukai, P.S. Aisen, J.L. Cummings, P.N. Tariot, B. Vellas, C.H. van Dyck, M. Boada, Y. Zhang, W. Li, C. Furtek, E. Mahoney, L. Harper Mozley, Y. Mo, C. Sur, D. Michelson. Randomized Trial of Verubecestat for Prodromal Alzheimer's Disease. New England Journal of Medicine 380 (2019) 1408-1420. https://doi.org/10.1056/NEJMoa1812840
[4] F. Meng, Y. Xi, J. Huang, P.W. Ayers. A curated diverse molecular database of blood-brain barrier permeability with chemical descriptors. Scientific Data 8 (2021) 289. https://doi.org/10.1038/s41597-021-01069-5
[5] OECD. Guidance Document on the Validation of (Quantitative) Structure-Activity Relationship [(Q)SAR] Models. OECD Series on Testing and Assessment No. 69, OECD Publishing, Paris, France, 2007. https://doi.org/10.1787/9789264085442-en
[6] T.I. Netzeva, A.P. Worth, T. Aldenberg, R. Benigni, M.T. Cronin, P. Gramatica, J.S. Jaworska, S. Kahn, G. Klopman, C.A. Marchant, G. Myatt, N. Nikolova-Jeliazkova, G.Y. Patlewicz, R. Perkins, D.W. Roberts, T.W. Schultz, D.T. Stanton, J.J. van de Sandt, W. Tong, G. Veith, C. Yang. Current Status of Methods for Defining the Applicability Domain of (Quantitative) Structure-Activity Relationships. Alternatives to Laboratory Animals 33 (2005) 155-173. https://doi.org/10.1177/026119290503300209
[7] J. Jaworska, N. Nikolova-Jeliazkova, T. Aldenberg. QSAR Applicability Domain Estimation by Projection of the Training Set in Descriptor Space: A Review. Alternatives to Laboratory Animals 33 (2005) 445-459. https://doi.org/10.1177/026119290503300508
[8] A. Tropsha. Best Practices for QSAR Model Development, Validation, and Exploitation. Molecular Informatics 29 (2010) 476-488. https://doi.org/10.1002/minf.201000061
[9] D. Gadaleta, G.F. Mangiatordi, M. Catto, A. Carotti, O. Nicolotti. Applicability Domain for QSAR Models. International Journal of Quantitative Structure-Property Relationships 1 (2016) 45-63. https://doi.org/10.4018/ijqspr.2016010102
[10] F. Sahigara, D. Ballabio, R. Todeschini, V. Consonni. Defining a novel k-nearest neighbours approach to assess the applicability domain of a QSAR model for reliable predictions. Journal of Cheminformatics 5 (2013) 27. https://doi.org/10.1186/1758-2946-5-27
[11] N. Aniceto, A.A. Freitas, A. Bender, T. Ghafourian. A novel applicability domain technique for mapping predictive reliability across the chemical space of a QSAR: reliability-density neighbourhood. Journal of Cheminformatics 8 (2016) 69. https://doi.org/10.1186/s13321-016-0182-y
[12] M. Mathea, W. Klingspohn, K. Baumann. Chemoinformatic Classification Methods and their Applicability Domain. Molecular Informatics 35 (2016) 160-180. https://doi.org/10.1002/minf.201501019
[13] W. Klingspohn, M. Mathea, A. ter Laak, N. Heinrich, K. Baumann. Efficiency of different measures for defining the applicability domain of classification models. Journal of Cheminformatics 9 (2017) 44. https://doi.org/10.1186/s13321-017-0230-2
[14] F. Sahigara, K. Mansouri, D. Ballabio, A. Mauri, V. Consonni, R. Todeschini. Comparison of Different Approaches to Define the Applicability Domain of QSAR Models. Molecules 17 (2012) 4791-4810. https://doi.org/10.3390/molecules17054791
[15] A. Rakhimbekova, T.I. Madzhidov, R.I. Nugmanov, T.R. Gimadiev, I.I. Baskin, A. Varnek. Comprehensive Analysis of Applicability Domains of QSPR Models for Chemical Reactions. International Journal of Molecular Sciences 21 (2020) 5542. https://doi.org/10.3390/ijms21155542
[16] M. Toplak, R. Močnik, M. Polajnar, Z. Bosnić, L. Carlsson, C. Hasselgren, J. Demšar, S. Boyer, B. Zupan, J. Stålring. Assessment of Machine Learning Reliability Methods for Quantifying the Applicability Domain of QSAR Regression Models. Journal of Chemical Information and Modeling 54 (2014) 431-441. https://doi.org/10.1021/ci4006595
[17] U. Norinder, L. Carlsson, S. Boyer, M. Eklund. Introducing Conformal Prediction in Predictive Modeling. A Transparent and Flexible Alternative to Applicability Domain Determination. Journal of Chemical Information and Modeling 54 (2014) 1596-1603. https://doi.org/10.1021/ci5001168
[18] R.P. Sheridan, B.P. Feuston, V.N. Maiorov, S.K. Kearsley. Similarity to Molecules in the Training Set Is a Good Discriminator for Prediction Accuracy in QSAR. Journal of Chemical Information and Computer Sciences 44 (2004) 1912-1928. https://doi.org/10.1021/ci049782w
[19] R.P. Sheridan. Three Useful Dimensions for Domain Applicability in QSAR Models Using Random Forest. Journal of Chemical Information and Modeling 52 (2012) 814-823. https://doi.org/10.1021/ci300004n
[20] T. Hanser, C. Barber, J.F. Marchaland, S. Werner. Applicability domain: towards a more formal definition. SAR and QSAR in Environmental Research 27 (2016) 865-881. https://doi.org/10.1080/1062936X.2016.1250229
[21] J.R. Mora, E.A. Marquez, N. Pérez-Pérez, E. Contreras-Torres, Y. Perez-Castillo, G. Agüero-Chapin, F. Martinez-Rios, Y. Marrero-Ponce, S.J. Barigye. Rethinking the applicability domain analysis in QSAR models. Journal of Computer-Aided Molecular Design 38 (2024) 9. https://doi.org/10.1007/s10822-024-00550-8
[22] S. Tiwari, K. Mądra-Gackowska, M. Gackowski, N. Park, Ł. Szeleszczuk. Predicting Blood–Brain Barrier Permeability from Experimental Data: An Interpretable and Externally Validated Machine Learning Framework. Pharmaceutics 18 (2026) 670. https://doi.org/10.3390/pharmaceutics18060670
[23] S. Tiwari, K. Mądra-Gackowska, M. Gackowski, Ł. Szeleszczuk. Evaluating the Incremental Value of Three-Dimensional Conformer Descriptors for Blood–Brain Barrier Permeability Prediction Using the B3DB Benchmark Dataset. Pharmaceutics 18 (2026) 1018. https://doi.org/10.3390/pharmaceutics18081018
[24] S. Prabhakar, P. Jayagopal, J.J. Blessy. Rule-based labels versus experimental endpoints: A systematic assessment of generalisation in QSAR models for ADMET prediction using fruit phytochemicals. Computational Biology and Chemistry 125 (2026) 109356. https://doi.org/10.1016/j.compbiolchem.2026.109356
[25] B. Zdrazil, E. Felix, F. Hunter, E.J. Manners, J. Blackshaw, S. Corbett, M. de Veij, H. Ioannidis, D.M. Lopez, J.F. Mosquera, M.P. Magarinos, N. Bosc, R. Arcila, T. Kizilören, A. Gaulton, A.P. Bento, M.F. Adasme, P. Monecke, G.A. Landrum, A.R. Leach. The ChEMBL Database in 2023: a drug discovery platform spanning multiple bioactivity data types and time periods. Nucleic Acids Research 52 (2023) D1180-D1192. https://doi.org/10.1093/nar/gkad1004
[26] T. Kalliokoski, C. Kramer, A. Vulpetti, P. Gedeck. Comparability of Mixed IC50 Data – A Statistical Analysis. PLoS ONE 8 (2013) e61007. https://doi.org/10.1371/journal.pone.0061007
[27] G.A. Landrum, S. Riniker. Combining IC 50 or K i Values from Different Sources Is a Source of Significant Noise. Journal of Chemical Information and Modeling 64 (2024) 1560-1567. https://doi.org/10.1021/acs.jcim.4c00049
[28] D. Rogers, M. Hahn. Extended-Connectivity Fingerprints. Journal of Chemical Information and Modeling 50 (2010) 742-754. https://doi.org/10.1021/ci100050t
[29] G.W. Bemis, M.A. Murcko. The Properties of Known Drugs. 1. Molecular Frameworks. Journal of Medicinal Chemistry 39 (1996) 2887-2893. https://doi.org/10.1021/jm9602928
[30] RDKit: open-source cheminformatics. https://www.rdkit.org
[31] F. Pedregosa, G. Varoquaux, A. Gramfort, V. Michel, B. Thirion, O. Grisel, M. Blondel, P. Prettenhofer, R. Weiss, V. Dubourg, J. Vanderplas, A. Passos, D. Cournapeau, M. Brucher, M. Perrot, E. Duchesnay. Scikit-learn: machine learning in Python. Journal of Machine Learning Research 12 (2011) 2825-2830.
[32] J.A. Hanley, B.J. McNeil. The meaning and use of the area under a receiver operating characteristic (ROC) curve. Radiology 143 (1982) 29-36. https://doi.org/10.1148/radiology.143.1.7063747
[33] D.C. Hoaglin, R.E. Welsch. The Hat Matrix in Regression and ANOVA. The American Statistician 32 (1978) 17-22. https://doi.org/10.1080/00031305.1978.10479237
[34] P.J. Rousseeuw, B.C. van Zomeren. Unmasking Multivariate Outliers and Leverage Points. Journal of the American Statistical Association 85 (1990) 633-639. https://doi.org/10.1080/01621459.1990.10474920
[35] H. Pajouhesh, G.R. Lenz. Medicinal chemical properties of successful central nervous system drugs. NeuroRX 2 (2005) 541-553. https://doi.org/10.1602/neurorx.2.4.541
[36] T.T. Wager, X. Hou, P.R. Verhoest, A. Villalobos. Moving beyond Rules: The Development of a Central Nervous System Multiparameter Optimization (CNS MPO) Approach To Enable Alignment of Druglike Properties. ACS Chemical Neuroscience 1 (2010) 435-449. https://doi.org/10.1021/cn100008c
[37] J.B. Baell, G.A. Holloway. New Substructure Filters for Removal of Pan Assay Interference Compounds (PAINS) from Screening Libraries and for Their Exclusion in Bioassays. Journal of Medicinal Chemistry 53 (2010) 2719-2740. https://doi.org/10.1021/jm901137j
[38] P. Ertl, A. Schuffenhauer. Estimation of synthetic accessibility score of drug-like molecules based on molecular complexity and fragment contributions. Journal of Cheminformatics 1 (2009) 8. https://doi.org/10.1186/1758-2946-1-8
[39] L.D. Pennington, D.T. Moustakas. The Necessary Nitrogen Atom: A Versatile High-Impact Design Element for Multiparameter Optimization. Journal of Medicinal Chemistry 60 (2017) 3552-3579. https://doi.org/10.1021/acs.jmedchem.6b01807
[40] C. Ballatore, D.M. Huryn, A.B. Smith. Carboxylic Acid (Bio)Isosteres in Drug Design. ChemMedChem 8 (2013) 385-395. https://doi.org/10.1002/cmdc.201200585
[41] R. Brenk, A. Schipani, D. James, A. Krasowski, I.H. Gilbert, J. Frearson, P.G. Wyatt. Lessons Learnt from Assembling Screening Libraries for Drug Discovery for Neglected Diseases. ChemMedChem 3 (2007) 435-444. https://doi.org/10.1002/cmdc.200700139
