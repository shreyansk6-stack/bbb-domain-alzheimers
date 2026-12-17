# Literature search: applicability-domain methodology

Purpose: close the gap identified in the *Journal of Cheminformatics* desk rejection
of 2026-12-16, which asked for "a more comprehensive review of the existing
methodological literature, particularly concerning the definition, assessment, and
comparison of applicability domains." This file is the reproducible record of that
search and the basis of the new contextualisation subsection.

**Searched 2026-12-16.**

## Why the first search missed this

`docs/literature-search.md` (2026-11-16) was designed to establish that the
*intersection* of BBB prediction and applicability domain was unclaimed. Every one of
its five queries required "blood-brain barrier" and "applicability domain" together.
It proved what it set out to prove, and the verdict there still stands. But it never
searched the AD methodology literature on its own terms, so the field that
§3.5 contributes to was never mapped. The desk rejection named exactly that gap.

## Method

Europe PMC returned HTTP 503 throughout this session, so the search ran against
**Crossref** (`api.crossref.org`) for bibliographic resolution and **NCBI E-utilities**
for abstracts. Crossref is the better index here regardless: the residual risk logged
in `docs/literature-search.md` is that Europe PMC does not cover the ACS, Wiley and
RSC back catalogue at abstract level, and that is precisely where this literature sits.

Candidate titles were assembled from the field's standard citation set, then each was
**resolved by exact title match** against Crossref; a record was accepted only when the
normalised returned title matched the queried title. Abstracts were then pulled from
PubMed by DOI and read. Nothing below is reported from a search-engine snippet.

Three queried titles did not match and were resolved separately:

- Netzeva et al. required the full ECVAM Workshop 52 subtitle.
- Mora et al. was resolved from its PMID via NCBI `esummary`.
- Gadaleta et al. is titled **"Applicability Domain for QSAR Models"** with no
  subtitle. The variant "where theory meets reality" circulating in reference lists
  is not the registered title. Cite the registered form.

Citation counts are Crossref `is-referenced-by-count` as of the search date, used only
to identify which papers the field treats as canonical.

## Verified records

| First author | Year | Venue | Cites | DOI |
| --- | --- | --- | --- | --- |
| Tropsha | 2010 | Molecular Informatics | 1940 | 10.1002/minf.201000061 |
| Netzeva (ECVAM Workshop 52) | 2005 | ATLA 33(2):155-173 | 683 | 10.1177/026119290503300209 |
| Sahigara | 2012 | Molecules 17:4791 | 676 | 10.3390/molecules17054791 |
| Jaworska | 2005 | ATLA | 562 | 10.1177/026119290503300508 |
| Sheridan | 2004 | J Chem Inf Comput Sci 44:1912 | 283 | 10.1021/ci049782w |
| Norinder | 2014 | J Chem Inf Model | 204 | 10.1021/ci5001168 |
| Mathea | 2016 | Molecular Informatics 35:160 | 161 | 10.1002/minf.201501019 |
| Gadaleta | 2016 | Int J Quant Struct-Prop Relat | 146 | 10.4018/ijqspr.2016010102 |
| Hanser | 2016 | SAR QSAR Environ Res 27:865 | 132 | 10.1080/1062936X.2016.1250229 |
| Sheridan | 2012 | J Chem Inf Model 52:814 | 121 | 10.1021/ci300004n |
| Sahigara | 2013 | J Cheminform 5:27 | 119 | 10.1186/1758-2946-5-27 |
| Klingspohn | 2017 | J Cheminform | 98 | 10.1186/s13321-017-0230-2 |
| Rakhimbekova | 2020 | Int J Mol Sci 21:5542 | 67 | 10.3390/ijms21155542 |
| Toplak | 2014 | J Chem Inf Model | 64 | 10.1021/ci4006595 |
| Aniceto | 2016 | J Cheminform | 58 | 10.1186/s13321-016-0182-y |
| Mora | 2024 | J Comput Aided Mol Des 38:9 | - | 10.1007/s10822-024-00550-8 |

The manuscript as submitted cited **one** AD methodology source, OECD 2007.

## What this literature establishes, and what it does to our claims

### The vocabulary we are missing

**Mathea et al. 2016** and **Klingspohn et al. 2017** split AD measures into two
families: **novelty detection**, which uses only the descriptor space and asks whether
an object is unusual, and **confidence estimation**, which uses the trained
classifier's own output to estimate the probability of error. All four of our domain
definitions (nearest-neighbour Tanimoto, Bemis-Murcko scaffold, Mahalanobis, leverage)
are novelty detection. We never assess a confidence-estimation measure, and we do not
currently use the field's terms for the distinction. This is the single cheapest
credibility fix in the paper, and it is also a limitation that has to be stated.

### §3.5's headline claim is a textbook identity, not a finding

§3.5 presents "Two of the three are one" as a result, with the leverage and Mahalanobis
equivalence derived in the text as though newly observed. It is a standard identity:
with an intercept in the model,

    h_ii = 1/n + D_i^2 / (n - 1)

so leverage is a monotone function of squared Mahalanobis distance from the covariate
centroid and the two rank identically. The relationship is textbook (it is Theorem 11.1
in standard linear-model treatments) and the monotone link is commonly attributed to
Rousseeuw and Van Zomeren (1990). Our observed correlation of exactly 1.000 across 492
of 492 compounds is not a discovery; it is the identity reproducing itself, and
obtaining anything else would have indicated a bug.

**This must be rewritten.** Presenting a known identity as a novel result is the
strongest available evidence for the editor's "needs better contextualisation"
judgment, and a referee in this field would catch it immediately. The defensible claim
is narrower and is about practice, not mathematics: AD studies and software
routinely offer leverage and Mahalanobis distance as separate, selectable domain
definitions, and practitioners report them as independent checks. Our contribution is
the empirical demonstration, on a real deployment set, that choosing between them is
not a choice at all. State the identity, cite it, and claim only the practice critique.

### The "definitions disagree" claim has a direct qualitative precedent

**Hanser et al. 2016** argues precisely that the spectrum of AD techniques rests on
incompatible definitions, that this "confuses the end users," and that it "makes the
comparison of the AD for different models almost impossible," and proposes a
three-level framework to converge the field. That is the qualitative form of what §3.5
measures. **Sahigara et al. 2012** had already compared descriptor-based AD approaches
on shared datasets and reported that different approaches flag different numbers of
test compounds as outside the domain; **Rakhimbekova et al. 2020** benchmarks AD
definitions systematically, albeit for reaction property models.

So the *claim* that standard AD definitions disagree is not new and cannot be
presented as new. What appears to be unclaimed is the **quantification as set
overlap**: reporting pairwise Jaccard indices between the compound sets that competing
definitions select on one model and one deployment-relevant dataset, and finding them
near-disjoint (0.010 to 0.15). Sahigara compares counts and model statistics, not set
membership. Reframe §3.5 from discovery to measurement, and credit Hanser for the
claim we are putting a number on.

### Klingspohn 2017 is the most important paper here, and it reframes our null

Klingspohn et al. benchmarked AD measures **for binary classification models**, our
exact setting, across six classifiers and ten datasets, using **AUC ROC** as the
criterion, our exact metric. Two of its conclusions bear directly on us:

1. **Class probability estimates consistently outperform novelty detection** at
   separating reliable from unreliable predictions, and previously proposed
   alternatives to class probabilities "do not perform better than the latter and are
   inferior in most cases." Our primary domain metric, nearest-neighbour Tanimoto
   similarity, is in the family this benchmark found weaker.
2. **The impact of defining an AD depends on the difficulty of the classification
   problem** and is largest in the range AUC ROC 0.7 to 0.9.

Our arms sit inside that band: proximal AUC 0.8352, property-matched control 0.8637,
random control 0.8894 (`results/confirmatory_real.txt`). So the published benchmark
predicts that AD restriction should matter *most* for a problem of this difficulty,
and we measured at most a small effect (dAUC +0.028, CI [-0.016, +0.075]).

These are not the same quantity. Klingspohn asks whether restricting to the AD improves
reliability discrimination; we ask whether AUC degrades in a target-proximal
subpopulation against matched controls. But they are close enough to be worth stating
as a tension, and doing so **converts the inconclusive primary endpoint from a
shortfall into a result**: at the difficulty level where domain restriction is supposed
to matter most, a similarity-based domain criterion carried little measurable
reliability signal, which is the direction Klingspohn's novelty-detection-versus-
confidence-estimation finding points. Also note that classification random forests,
our model class, performed best on average in that benchmark.

**Sheridan 2004** established similarity to the training set as a useful accuracy
discriminator; **Sheridan 2012** then showed that similarity alone is much weaker than
three parameters used together, and that single-parameter domain estimates leave
discrimination on the table. Our single-parameter primary metric is the weak version by
this literature's own account, which is a limitation to state rather than hide.

### Mora 2024 is a published call that this paper answers

**Mora et al. 2024** reports that predictions wrongly tagged reliable by AD methods
concentrate in the subspaces with the highest error rates, concludes that "the actual
reliability measures of model predictions are often unreliable," and calls for "more
stringent AD analysis guidelines" in which any selected AD method is "rigorously
validated to demonstrate its suitability for the model space over which it is applied."

That last clause is this paper's thesis, stated by someone else in 2024, in a
peer-reviewed venue. Citing it is strictly an asset: it establishes that the question
is live and that the paper responds to a specific published demand rather than
asserting its own importance. It also supplies the mechanism behind our confounding
result, namely inhomogeneity of the AD space.

### Scaffolding for the introduction

**Netzeva 2005** (ECVAM Workshop 52) and **Jaworska 2005** are the canonical statements
of the AD problem; **Tropsha 2010** is the best-practices anchor; **Gadaleta 2016** is
the practitioner-facing review; **Norinder 2014** introduces conformal prediction as a
principled alternative with an interpretable error guarantee; **Toplak 2014** shows
machine-learning reliability scores can outperform similarity-based scores for
regression; **Aniceto 2016** and **Sahigara 2013** are method proposals that show the
field's activity level.

## What survives as novel

Unaffected by anything above:

1. **Coverage measured against deployment chemistry rather than held-out splits.** No
   paper in this set measures a model's domain coverage against the target-directed
   chemistry the model is actually applied to. This remains the paper's core claim and
   the November search's verdict stands.
2. **BACE1 cannot be audited** (§3.2), 89 labelled compounds within Tanimoto 0.35.
3. **No off-the-shelf BBB tool can be evaluated without contamination** (§3.7).
4. **Roughly half of a naively measured domain effect is physicochemical confounding**
   (§3.4). Nothing in this literature decomposes a domain effect this way, and Mora
   2024 supplies a mechanism rather than a precedent.
5. **The circularity argument**: defining a domain on physicochemical descriptors and
   then property-matching controls is structurally impossible to satisfy (§3.5).

## Actions

1. Add a §1 subsection contextualising the AD methodology literature, using the
   novelty-detection versus confidence-estimation distinction as its spine.
2. Rewrite §3.5: state the leverage-Mahalanobis identity as known and cited, keep only
   the practice critique; reframe the disagreement finding as quantification of
   Hanser's claim.
3. Cite Klingspohn in §3.3 and §4.1 and state the tension with the 0.7-0.9 finding.
4. Cite Mora 2024 in §1 as the published call this audit answers.
5. Add to §4.4: only novelty-detection measures were assessed; no
   confidence-estimation or conformal measure was evaluated.
6. Add to §4.4: the primary domain metric is single-parameter, weaker than the
   multi-parameter estimates of Sheridan 2012 by that paper's own result.
7. Add the 16 references. Each new number entering prose needs an assertion in
   `scripts/check_consistency.py`, per `CLAUDE.md`.

None of this touches `scripts/confirmatory.py`, the frozen pre-registration, or any
recorded number.
