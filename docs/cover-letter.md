# Cover letter — *Molecular Informatics*

> Ready to paste into the submission system. **Venue chosen 2026-12-19** after a
> second desk rejection, on scope, from the *Journal of Computer-Aided Molecular
> Design*; see decision-log entry 32. Article type: Full Paper. Deliberately shorter
> than the two letters that preceded it: both failed at triage, so the reason to
> review this paper now sits in the first two paragraphs. If the venue changes, the
> title above, the opening two paragraphs and the desk-check rules in
> `scripts/check_consistency.py` are what need editing.

---

Dear Editors,

I submit for your consideration, as a Full Paper, **"Applicability domain of
blood–brain barrier predictors in Alzheimer's target chemical space: a methods audit
and domain-constrained design."**

This manuscript reports no new QSAR model, and it is not the application of an
existing computational method to a data set. It measures whether an established
practice is valid where it is actually used. A standard Alzheimer's virtual-screening
pipeline ranks compounds for predicted target activity and filters the hits through a
published blood–brain barrier model. The first stage receives intense methodological
scrutiny; the second is treated as a commodity. I asked whether that filter is being
applied inside its own applicability domain, and what a naive measurement of the
answer gets wrong.

The work is organised around the classification applicability-domain taxonomy of
Mathea, Klingspohn and Baumann, published in this journal in 2016, and reads its own
bounded result against Klingspohn et al. (2017). Professor F. Javier Luque, editor of
the *Journal of Computer-Aided Molecular Design*, returned the manuscript with the
assessment that it would be better suited to a journal specialising in cheminformatics
or molecular informatics. I am following that advice.

**The most transferable result is a confounding decomposition.** An unmatched control
gives ΔROC-AUC +0.055, interval excluding zero. A control matched on MW, cLogP and
TPSA halves it to +0.028, 95% CI [−0.016, +0.075]. Roughly half of a naively measured
domain effect is physicochemical, so any domain audit run without property-matched
controls overstates by about a factor of two. That is a claim about method, and it
applies to domain audits in general rather than to BBB models in particular.

**My pre-registered primary endpoint is inconclusive and I report it as such.**
Against a minimum detectable effect of 0.061, degradation is bounded below
approximately 0.06 AUC, never excluded. All three arms fall inside the AUC ROC 0.7 to
0.9 band where Klingspohn et al. report the benefit of a classification domain to be
largest, so the effect was bounded in the regime where restriction should matter most.

Three further results are findings about method rather than about effect size:

- **Published applicability-domain coverage figures are correct and uninformative.**
  Three recent reports give 93.9%, 94.8% and "complete structural coverage", all
  computed on held-out splits of the training distribution, where high coverage
  follows by construction. Measured against the chemistry the filter is deployed on,
  81.8–89.4% of BACE1 actives and 21.7–36.4% of AChE actives fall outside the domain.
- **Competing domain definitions select barely overlapping compound sets**, at Jaccard
  0.13–0.14 against the primary definition and as little as 0.010 against one another.
  That they rest on incompatible conceptions has been argued before, notably by Hanser
  et al. (2016); how far the selected sets diverge has not been reported. A related
  practical point: leverage and Mahalanobis distance are routinely offered as
  independent domain checks when, for a model with an intercept, they are a single
  statistic. A study reporting both has checked its coverage once, not twice.
- **For BACE1 the question cannot be asked at all**, and **no off-the-shelf BBB tool
  can be evaluated without contamination**, every one being trained on the only public
  ground truth. These are limits on what public data can currently support.

The study was pre-registered on OSF Registries before analysis
([10.17605/OSF.IO/UQR62](https://doi.org/10.17605/OSF.IO/UQR62)), with the
confirmatory script SHA-256 gated so it could run exactly once, and label-permutation
validation standing in for blinding. All code, the registration with its amendments, a
dated decision log of 32 entries and every result file are public. One section may
interest you beyond the immediate question: pre-registration constrained my analytic
flexibility as intended, but did not stop me registering a design protocol that was
internally inconsistent. Execution exposed three defects invisible at registration,
including a ranking rule that selected *against* the novelty it was meant to ensure. I
report all three with their costs quantified rather than repairing them silently.

The manuscript is original, is not under consideration anywhere, and has not been
published. **It is posted as a preprint on Research Square** under CC BY, deposited
through Springer Nature's In Review service at the previous submission. It is a
single-author paper and I declare no competing interests. Three Supporting Information
files accompany it: `Supporting_Information.pdf` (S1 to S6),
`design_proposals.csv` (the 793 design products, machine-readable) and
`decision_log.pdf`.

I have not suggested reviewers. The few people with close topical expertise are the
authors of the work this manuscript either criticises or builds on directly, and a
suggestion from either group seemed worse than none; I would rather leave the choice
with the editors.

Thank you for your consideration.

Sincerely,

**Shreyan Kancharla**, corresponding and sole author
Davidson College, Davidson, NC 28035, USA
shkancharla@davidson.edu
ORCID: [0009-0009-8654-110X](https://orcid.org/0009-0009-8654-110X)


---

## Note on suggested reviewers

**Deliberately none**, and now for a second reason: the taxonomy this paper is built
on is the editor-in-chief's own, so the obvious expert is the person who will be
reading it anyway.

The general reason stands. The only people with close topical expertise are the
authors of the three coverage papers this manuscript criticises, which is the
suggestion most likely to be read as self-serving or to draw a defensive review. Do
not suggest Mathea, Klingspohn or Baumann, whose taxonomy the paper adopts, nor Mora
et al. or Hanser et al., whose findings it builds on; a reviewer whose work the paper
depends on is as awkward as one whose work it criticises.

If the submission form makes the field mandatory, reasonable starting points are
authors of recent applicability-domain or model-validation work in this journal or in
*Journal of Chemical Information and Modeling*. The methodology search record
(`docs/literature-search-ad-methodology.md`) lists sixteen such groups with verified
DOIs. Verify the current affiliation and institutional email from the publisher's page
of their most recent paper before entering anything.
