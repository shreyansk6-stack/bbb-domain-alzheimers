# Cover letter — *Journal of Computer-Aided Molecular Design*

> Ready to paste into the submission system. **Venue chosen 2026-12-17** after
> reading the publishers' own guidelines; the evidence and the ranked alternatives are
> in `docs/submission-checklist.md` and decision-log entry 31. Article type: Original
> Paper. If the venue changes, the title above, the scope paragraph, the funding
> paragraph and the closing note on reviewers are the places that need editing.

---

Dear Editors,

I submit for your consideration, as an Original Paper, **"Applicability domain of
blood–brain barrier predictors in Alzheimer's target chemical space: a methods audit
and domain-constrained design."**

A standard Alzheimer's virtual-screening pipeline ranks compounds for predicted
target activity and then filters the hits through a published blood–brain barrier
model. The first stage receives intense methodological scrutiny; the second is
treated as a commodity. I asked whether that BBB filter is being applied inside its
own applicability domain.

The applicability domain is of course not an unexamined concept, and the manuscript
is positioned against that literature rather than against its absence. What has not
been done is the specific validation that Mora et al. called for in this journal in
2024: that "any selected AD method should be rigorously validated to demonstrate its
suitability for the model space over which it is applied"
([10.1007/s10822-024-00550-8](https://doi.org/10.1007/s10822-024-00550-8)). For the
BBB filters used in Alzheimer's screening, it has not been. Published coverage figures
are computed on held-out splits of the training distribution, not on the
target-directed chemistry the filter is pointed at. This manuscript supplies that
measurement.

**I should state plainly that my pre-registered primary endpoint is inconclusive.**
Prediction degradation on target-proximal chemistry was ΔAUC +0.028, 95% CI
[−0.016, +0.075], against a registered support threshold of 0.06 and a minimum
detectable effect of 0.061. I report it as "no degradation larger than
approximately 0.06 AUC," never as no degradation. It is worth noting where that bound
sits: Klingspohn et al. report that the benefit of imposing a classification
applicability domain is largest at AUC ROC 0.7 to 0.9, and all three of my arms fall
inside that band, so the effect was bounded in the regime where domain restriction
should matter most.

I submit the paper because the surrounding analyses are, I think, the more
consequential result, and because each is a finding about *method* rather than about
effect size:

- **Published applicability-domain coverage figures are correct and uninformative.**
  Three recent reports (from two groups) give 93.9%, 94.8% and "complete structural
  coverage" — all computed on held-out splits of the training distribution, where
  high coverage follows by construction. Measured instead against the chemistry the
  filter is deployed on, 81.8–89.4% of BACE1 actives and 21.7–36.4% of AChE actives
  fall outside the domain.
- **Roughly half of a naively measured domain effect is physicochemical
  confounding.** An unmatched random control gives +0.055; a propensity-matched
  control on MW, cLogP and TPSA gives +0.028. Studies using unmatched controls will
  overstate domain effects. I believe this is the most transferable result in the
  paper: it implies that any domain audit without property-matched controls
  overstates by roughly a factor of two.
- **Competing domain definitions select barely overlapping compound sets.** That they
  rest on incompatible conceptions of a domain has been argued before, notably by
  Hanser et al. (2016); what has not been reported is how far the selected sets
  actually diverge. Here they overlap the primary definition at Jaccard 0.13–0.14 and
  one another at as little as 0.010. A related practical point: leverage and
  Mahalanobis distance are routinely offered as independent domain checks when, for a
  model with an intercept, they are a single statistic and rank compounds identically.
  A study reporting both has checked its coverage once, not twice.
- **For BACE1 the question cannot be asked at all**, and **no off-the-shelf BBB tool
  can be independently evaluated**, because the available tools are trained on the
  only available public ground truth. These are limits on what public data can
  currently support, and I think the field should know them.

The study was pre-registered on OSF Registries before analysis
([10.17605/OSF.IO/UQR62](https://doi.org/10.17605/OSF.IO/UQR62)), with the analysis
pipeline SHA-256 gated so the confirmatory script could run exactly once, and
label-permutation validation standing in for blinding. All code, the registration
with its amendments, a dated decision log and every result file are public.

One section may interest you beyond the immediate question.
**Pre-registration constrained my analytic flexibility as intended, but did not
prevent me from registering a design protocol that was internally inconsistent.**
Execution revealed three defects invisible at registration: a ranking rule that
selected *against* the novelty it was meant to ensure, a novelty filter not executable
as written, and a structural filter that forbade 40% of its own transformation
catalogue, including the single most valuable transformation in it. I report all
three, with their downstream costs quantified, rather than silently repairing them. I
am not aware of this failure mode being documented in cheminformatics, and I think
registered computational protocols need a dry-run requirement that registered clinical
protocols effectively get for free.

The work fits the journal's interest in the methodology and critical evaluation of
computational molecular design, and follows directly on applicability-domain
methodology the journal has recently published. It is original and is not under
consideration elsewhere. It is a single-author paper. I declare no competing
interests.

Three files accompany the manuscript as supplementary material: Online Resource 1,
the Supplementary Information S1 to S6; Online Resource 2, the 793 design products as
a machine-readable CSV; and Online Resource 3, the complete dated decision log. All
code, the registration with its amendments and every result file are public, and the
Data and code availability statement gives the repository.

I have not suggested reviewers. The small number of people with close topical
expertise here are the authors of the work this manuscript either criticises or builds
on directly, and a suggestion from either group seemed worse than none; I would rather
leave the choice entirely with the editors.

**Funding.** This research received no specific grant from any funding agency in the
public, commercial or not-for-profit sectors; no compound reported was synthesised or
assayed, and all costs were computational. The work was carried out by an
undergraduate author without grant support. I am content for the article to appear
under the journal's subscription model, and will pursue open access only if it is
covered by my institution's Springer Nature agreement at no cost to me.

Thank you for your consideration.

Sincerely,

**Shreyan Kancharla**, corresponding and sole author
Davidson College, Davidson, NC 28035, USA
shkancharla@davidson.edu
ORCID: [0009-0009-8654-110X](https://orcid.org/0009-0009-8654-110X)


---

## Note on suggested reviewers

**Deliberately none.** Springer Nature's editor-facing guidance strongly advises
against using unsolicited reviewer suggestions from authors, and directs editors to
invite them only when their own routes fail. This is a specialist venue whose editors
know this area, and the only people with close topical expertise are the authors of
the three coverage papers this manuscript criticises — the suggestion most likely to
be read as self-serving or to draw a defensive review.

If the submission form makes the field mandatory, reasonable starting points are
authors of recent applicability-domain or model-validation work in this journal,
*Journal of Chemical Information and Modeling* or *Molecular Informatics*. The
methodology search record (`docs/literature-search-ad-methodology.md`) lists sixteen
such groups with verified DOIs. Do not suggest Mora et al., whose paper the cover
letter leans on, or Klingspohn et al. and Hanser et al., whose findings the manuscript
builds on directly; a reviewer whose work the paper depends on is as awkward as one
whose work it criticises. Verify the current affiliation and institutional email from
the publisher's page of their most recent paper before entering anything.
