# Cover letter — *ADMET and DMPK*

> Ready to paste into the submission system, with **one manual step left**: the three
> referees below need their current institutional e-mail addresses, which this journal
> requires in the letter. They are deliberately not stored in this public repository,
> because they are third parties' addresses. Verify each from the corresponding-author
> line of that person's most recent paper and add it in Word before upload.
>
> **Venue chosen 2026-12-19** after desk rejections from *Journal of Cheminformatics*
> and the *Journal of Computer-Aided Molecular Design*; see decision-log entry 32 and
> the stopping rule. Article type: Original scientific paper.

---

Dear Editors,

I submit for your consideration **"Applicability domain of blood–brain barrier
predictors in Alzheimer's target chemical space: a methods audit and
domain-constrained design."** The work is original and unpublished, it is not under
consideration by any other journal, and it has not been posted as a preprint.

**What the paper reports.** A standard Alzheimer's virtual-screening pipeline ranks
compounds for predicted target activity and then filters the survivors through a
published blood–brain barrier permeability model. The first stage receives intense
methodological scrutiny; the second is treated as a commodity. This manuscript asks
whether that filter is being applied inside its own applicability domain, and what a
naive measurement of the answer gets wrong.

**The most transferable result is a confounding decomposition.** An unmatched control
gives ΔROC-AUC +0.055, interval excluding zero. A control matched on molecular weight,
cLogP and TPSA halves it to +0.028, 95% CI [−0.016, +0.075]. Roughly half of a naively
measured domain effect is physicochemical, so any domain audit run without
property-matched controls overstates it by about a factor of two. That is a claim
about method, and it holds for domain audits in general rather than for permeability
models in particular.

**The pre-registered primary endpoint is inconclusive and is reported as such.**
Against a minimum detectable effect of 0.061, degradation is bounded below
approximately 0.06 AUC, never excluded. All three arms fall inside the AUC ROC 0.7 to
0.9 band in which the benefit of a classification domain is reported to be largest, so
the effect was bounded in the regime where restriction should matter most.

Three further results are findings about method rather than about effect size.
Published applicability-domain coverage figures of 93.9%, 94.8% and "complete
structural coverage" are correct and uninformative, all being computed on held-out
splits of the training distribution; measured against the chemistry the filter is
deployed on, 81.8–89.4% of BACE1 actives and 21.7–36.4% of acetylcholinesterase
actives fall outside the domain. Competing domain definitions select barely
overlapping compound sets, at Jaccard 0.13–0.14 against the primary definition and as
little as 0.010 against one another, and leverage and Mahalanobis distance, routinely
offered as independent checks, are a single statistic for any model with an intercept.
For BACE1 the question cannot be asked at all, and no off-the-shelf tool can be
evaluated without contamination, every one being trained on the only public ground
truth.

**How this fits the journal.** *ADMET and DMPK* publishes the determination and
prediction of drug permeability, and the blood–brain barrier models audited here are
among the most widely deployed permeability predictors in the literature. The paper
does not propose a new model; it tests whether the existing ones are being used within
the conditions under which they were validated, which is a question about the
reliability of permeability prediction as practised.

The study was pre-registered on OSF Registries before analysis
([10.17605/OSF.IO/UQR62](https://doi.org/10.17605/OSF.IO/UQR62)), with the confirmatory
script SHA-256 gated so that it could run exactly once, and label-permutation
validation standing in for blinding. All code, the registration with its amendments, a
dated decision log of 32 entries and every result file are public. One section may
interest you beyond the immediate question: pre-registration constrained my analytic
flexibility as intended, but did not stop me registering a design protocol that was
internally inconsistent, and execution exposed three defects invisible at registration.
I report all three with their costs quantified rather than repairing them silently.

It is a single-author paper and I declare no conflict of interest. No funding was
received. Supplementary material (S1 to S6) and two research data files, the 793 design
products and the full decision log, accompany the manuscript, together with a graphical
abstract.

**Three potential referees**, none of whom has any connection to this work, and two of
whom are outside the author's country:

1. **Prof. Ulf Norinder**, Department of Computer and Systems Sciences, Stockholm
   University, Sweden. Works on conformal prediction and applicability-domain
   estimation for classification models. (e-mail: add before upload)
2. **Dr Domenico Gadaleta**, Laboratory of Environmental Chemistry and Toxicology,
   Istituto di Ricerche Farmacologiche Mario Negri IRCCS, Milan, Italy. Published on
   applicability domain for QSAR models. (e-mail: add before upload)
3. **Prof. Alexander Tropsha**, Eshelman School of Pharmacy, University of North
   Carolina at Chapel Hill, USA. Works on QSAR model validation and its best
   practices. (e-mail: add before upload)

Thank you for your consideration.

Sincerely,

**Shreyan Kancharla**, corresponding and sole author
Davidson College, Davidson, NC 28035, USA
shkancharla@davidson.edu
ORCID: [0009-0009-8654-110X](https://orcid.org/0009-0009-8654-110X)


---

## Note on suggested reviewers

**This journal makes them mandatory**, which reverses the position held through the
three previous submissions. Its submission checklist requires "a cover letter
including at least three suggested referees", and its reviewing policy adds that at
least two must be from a country other than the authors'. Suggesting none is therefore
not an option here, and a submission that omits them risks the journal's 1,500 EUR
non-compliance fee.

**Who was excluded, and why.** The authors of the three coverage papers this
manuscript criticises, because that suggestion reads as self-serving or invites a
defensive review. Mathea, Klingspohn and Baumann, Hanser et al., and Mora et al.,
because the paper builds on their findings directly and a reviewer whose work the
argument depends on is as awkward as one whose work it criticises.

**Who was chosen.** Three people who work on applicability domain and model validation
and who are in neither group. Norinder and Gadaleta satisfy the different-country
rule. Affiliations above are as of each author's most recent work and **must be
re-verified**, along with the institutional e-mail address, from the publisher's page
of that paper before anything is entered. Do not guess an address: a wrong one is
worse than a substitution, and reasonable substitutes with the same profile are listed
in `docs/literature-search-ad-methodology.md`.
