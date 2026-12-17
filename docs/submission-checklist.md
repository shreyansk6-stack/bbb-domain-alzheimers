# Submission checklist

> **SUBMITTED 2026-12-17 to the *Journal of Computer-Aided Molecular Design***,
> ID `92840f64-eaf9-4449-8fb5-c1f07f784f3c`, in Technical Check. The steps below are
> the record of what was done, kept for the next venue if there is one. See
> `docs/submission-record.md` for the submission entry and the open ORCID item.
>
> Venue chosen 2026-12-17: the *Journal of Computer-Aided Molecular Design*
> (Springer Nature, hybrid, Original Paper). Submit through the **Submit manuscript**
> link on <https://link.springer.com/journal/10822>; which platform it opens was not
> verified from here, so follow that link rather than a remembered URL. Desk rejected
> by *Journal of Cheminformatics* on
> 2026-12-16 without peer review and reframed the same day; see
> `docs/submission-record.md` for the grounds and the response, and decision-log
> entry 31 for the venue reasoning and the ranked alternatives.
> `docs/decisions.md` stands at 31 entries.

Run `./env/bin/python -I scripts/check_consistency.py` before submitting. It
verifies every headline number in the manuscript, SI and cover letter against the
recorded result files, fails loudly on leftover placeholders, and now also asserts
the journal's own desk-check rules: abstract 150 to 250 words, four to six keywords,
and no surviving reference to an Additional file.

---

## The upload set

Everything below is built by `./env/bin/python -I scripts/build_docx.py` and sits in
`docs/submission/`. Nothing there is hand-edited; the Markdown is the source.

| | File | Is | From |
| --- | --- | --- | --- |
| OK | `manuscript.docx` | the manuscript, figures embedded in the text | `docs/manuscript-submission.md` |
| OK | `ESM_1.pdf` | Online Resource 1, Supplementary Information S1 to S6 | `docs/supplementary.md` |
| OK | `ESM_2.csv` | Online Resource 2, all 793 structures | `results/design_proposals.csv` |
| OK | `ESM_3.pdf` | Online Resource 3, decision log, 31 entries | `docs/decisions.md` |
| OK | `cover-letter.docx` | cover letter, internal notes stripped | `docs/cover-letter.md` |

Figures are embedded in the manuscript file, which is what Springer Nature asks for
at initial submission. If the system asks for them separately they are
`results/fig1_chemical_space.png`, `results/fig2_forest.png`,
`results/fig3_domain_definitions.png` and `results/design_proposals.png`, all
verified at 300 dpi.

## Ready

| | Item | Where |
| --- | --- | --- |
| OK | Abstract, 249 words, unstructured, inside the 150 to 250 rule | manuscript |
| OK | Six keywords, inside the four to six rule | manuscript |
| OK | Statements and Declarations before the reference list | manuscript |
| OK | References, all DOIs Crossref-verified; every one cited in text, gated | manuscript |
| OK | Corresponding author and ORCID `0009-0009-8654-110X`, verified | manuscript, cover letter |
| OK | Pre-registration public | [10.17605/OSF.IO/UQR62](https://doi.org/10.17605/OSF.IO/UQR62) |
| OK | Code and data manifests public | GitHub repo |
| OK | Suggested reviewers: deliberately none, stated in the letter | cover letter |

**The paper is single-author as of 2026-11-25.** The prospective second author made
no contribution and asked not to be included, and was removed from the OSF
contributor list. The contributions statement, declarations and cover letter all
match. The §4.4 limitation on medicinal-chemistry review stands and is the only
honest reading: the catalogue assessment is literature-grounded reasoning by the
author, not bench judgement.

## Venue: chosen, with the alternatives kept

Read against the publishers' own pages on 2026-12-17, not third-party indexes, which
disagree with one another.

| | Venue | Model | Why, and the risk |
| --- | --- | --- | --- |
| 1 | ***Journal of Computer-Aided Molecular Design*** | Springer Nature, hybrid | Published Mora et al. 2024, a critical applicability-domain analysis with no experimental validation, which calls for exactly the validation this manuscript performs. Demonstrated precedent at the venue for this genre. **Risk:** the stated scope gives priority to papers with experimental validation, and this is an audit of existing methods. Accepted as a priority rule rather than a bar. |
| 2 | *Molecular Informatics* | Wiley, hybrid | Published Mathea, Klingspohn and Baumann 2016, the taxonomy this paper is organised around; Baumann edits it. **Risk:** states outright that the mere application of existing computational methods to a data set will not be accepted. |
| 3 | *ADMET & DMPK* | fully OA, **no charge at all** | Indexed, DOAJ-listed, CC BY, review reported at about four weeks, and permeability prediction is its subject. The floor that is certain to be reachable. |
| 4 | *Journal of Chemical Information and Modeling* | ACS, hybrid | Highest profile and the home of Sheridan, Norinder and Toplak. **Risk:** states it will not consider straightforward applications without adequate experimental validation, and desk-rejects heavily. Last, not first, for that reason. |

If the venue changes, four things need editing and nothing else: the title line of
`docs/cover-letter.md`, its scope paragraph, its funding paragraph, and the three
desk-check rules in `scripts/check_consistency.py`. Reinstate
`docs/apc-waiver-request.md` only for a fully open-access venue; it is superseded,
not deleted.

## Do at submission, in this order

1. Run **`./env/bin/python -I scripts/build_docx.py`**. It runs the consistency
   check first and writes nothing if that fails. It also refuses to write a PDF in
   which any character was dropped.
2. Upload `manuscript.docx` as the manuscript, then `ESM_1.pdf`, `ESM_2.csv` and
   `ESM_3.pdf` as supplementary files, in that order, so the numbering the text
   cites is the numbering the system assigns. Captions:
   - Online Resource 1. Supplementary Information S1 to S6.
   - Online Resource 2. Design products, all 793 structures, machine-readable CSV.
   - Online Resource 3. Decision log, 31 dated entries.
3. Article type: **Original Paper**.
4. Enter the ORCID `0009-0009-8654-110X`. Single author, add no co-author.
5. Paste or attach the cover letter. Enter the Competing Interests and Author
   Contribution statements in the submission interface as well as in the file:
   Springer Nature publishes only what the interface captures.
6. **Choose the subscription track, not Open Choice.** Hybrid means the
   subscription route carries no charge. Ask the library whether the institutional
   Springer Nature agreement would cover open access at no cost to you; if it
   would, it can be switched after acceptance. Do not agree to an APC.
7. `docs/manuscript.md` is the working draft and carries a DRAFT banner. Never
   upload it.

If a computer-use agent is doing the clicking, `docs/submission-agent-prompt.md`
holds the prompt, the exact field values and the rule for resolving any mismatch
between the form and this checklist.

## Notes

- **In-text citations are author–year; the reference list is numbered.** Springer
  Nature accepts format-free initial submission, so this can be reconciled at
  revision rather than now.
- **§3.9 is a summary**; the full design component is in SI S1. If a reviewer asks
  for it in the main text, the material is written and can be moved back.
- **The §4.4 limitation on medicinal-chemistry review is permanent.** No chemist
  reviewed the catalogue; `docs/catalogue-review.md` is literature-grounded
  reasoning by the author. Do not soften it.
- Two working copies exist: `~/Documents/bbb-domain-alzheimers` (original, was
  TCC-blocked) and `~/Desktop/bbb-domain-alzheimers` (clone, current). Everything
  is pushed to GitHub; `git pull` in the original once file access is restored,
  then delete whichever copy you do not want.
