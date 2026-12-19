# Submission checklist

> **Ready for *Molecular Informatics*** (Wiley, hybrid, **Full Paper**), reformatted
> 2026-12-19. Not yet submitted. Submit at <https://www.editorialmanager.com/minf>,
> verified against the journal's author guidelines; if that address has moved, reach
> it from the journal's Wiley page rather than from memory.
>
> **Desk rejected twice, both on fit, never on substance**: *Journal of
> Cheminformatics* 2026-12-16 (contextualisation and breadth), *Journal of
> Computer-Aided Molecular Design* 2026-12-19 (scope, two days after submission). The
> second letter named molecular informatics as the right home. See
> `docs/submission-record.md` for both and decision-log entry 32 for the reasoning.
>
> **Stopping rule:** if this venue also declines to review, the paper goes to
> *ADMET & DMPK* immediately and the search ends there.

Run `./env/bin/python -I scripts/check_consistency.py` before submitting. It verifies
every headline number in the manuscript, SI and cover letter against the recorded
result files, fails on leftover placeholders, and asserts this journal's desk-check
rules: abstract 600 to 1000 characters, at most five keywords in alphabetical order,
and no surviving reference to an Additional file or an Online Resource.

---

## The upload set

Built by `./env/bin/python -I scripts/build_docx.py` into `docs/submission/`. Nothing
there is hand-edited; the Markdown is the source.

| | File | Is | From |
| --- | --- | --- | --- |
| OK | `manuscript.docx` | Main Document: manuscript with tables and graphics embedded in the text, as this journal requires | `docs/manuscript-submission.md` |
| OK | `Supporting_Information.pdf` | Supporting Information S1 to S6 | `docs/supplementary.md` |
| OK | `design_proposals.csv` | Supporting data file, all 793 structures | `results/design_proposals.csv` |
| OK | `decision_log.pdf` | Supporting data file, decision log, 32 entries | `docs/decisions.md` |
| OK | `toc_graphic.png` | Table of Contents graphic, 4.96 cm wide against the 5 cm cap | `scripts/make_toc_graphic.py` |
| OK | `cover-letter.docx` | cover letter, internal notes stripped | `docs/cover-letter.md` |

Figures are embedded in the Main Document, which is what this journal asks for at
initial submission. Separate 300 dpi files, if requested at revision:
`results/fig1_chemical_space.png`, `results/fig2_forest.png`,
`results/fig3_domain_definitions.png`, `results/design_proposals.png`.

## Ready

| | Item | Where |
| --- | --- | --- |
| OK | Abstract, 996 characters, inside the 600 to 1000 rule | manuscript |
| OK | Five keywords, alphabetical, at the journal's maximum | manuscript |
| OK | Table of Contents graphic, colour, inside the 5 cm cap | `results/toc_graphic.png` |
| OK | Declarations before the reference list, competing interests included | manuscript |
| OK | References, all DOIs Crossref-verified; every one cited in text, gated | manuscript |
| OK | Corresponding author and ORCID `0009-0009-8654-110X`, verified | manuscript, cover letter |
| OK | Preprint disclosed in the cover letter | cover letter |
| OK | Pre-registration public | [10.17605/OSF.IO/UQR62](https://doi.org/10.17605/OSF.IO/UQR62) |
| OK | Suggested reviewers: deliberately none, stated in the letter | cover letter |

**Not restyled, deliberately.** Wiley lists this journal as free format at initial
submission, so in-text citations stay author and year and the reference list stays
numbered. Conversion to the journal's superscript square-bracket style with CASSI
journal abbreviations waits for revision.

**The paper is single-author as of 2026-11-25.** The prospective second author made no
contribution and asked not to be included, and was removed from the OSF contributor
list. The §4.4 limitation on medicinal-chemistry review stands and is the only honest
reading: the catalogue assessment is literature-grounded reasoning by the author, not
bench judgement.

## Venue: the ranked list as it now stands

Read against the publishers' own pages, not third-party indexes. Struck entries are
closed.

| | Venue | Model | Status |
| --- | --- | --- | --- |
| 1 | ***Molecular Informatics*** | Wiley, hybrid | **Current target.** Published Mathea, Klingspohn and Baumann 2016, the taxonomy this paper is organised around; Baumann edits it. Named by the JCAMD letter. **Its clause to pre-empt:** manuscripts describing the mere application of existing computational methods to a data set will not be accepted. The cover letter answers this in its opening paragraph. |
| 2 | *ADMET & DMPK* | fully OA, **no charge at all** | The floor, and the stopping point. Indexed, DOAJ-listed, CC BY, review reported at about four weeks, permeability prediction is its subject. |
| ~~x~~ | ~~*Journal of Cheminformatics*~~ | BMC | Desk rejected 2026-12-16. |
| ~~x~~ | ~~*Journal of Computer-Aided Molecular Design*~~ | Springer Nature | Desk rejected 2026-12-19. |
| ~~x~~ | ~~*Journal of Chemical Information and Modeling*~~ | ACS | Dropped. It states it will not consider straightforward applications without adequate experimental validation, which is the clause that has now ended two submissions, and ACS preprint policy is journal-dependent while a Research Square preprint is live. |

If the venue changes, three things need editing and nothing else: the title line and
opening two paragraphs of `docs/cover-letter.md`, the desk-check rules in
`scripts/check_consistency.py`, and the draft banner in `docs/manuscript.md`.
Reinstate `docs/apc-waiver-request.md` only for a fully open-access venue; it is
superseded, not deleted.

## Do at submission, in this order

1. Run **`./env/bin/python -I scripts/build_docx.py`**. It runs the consistency check
   first and writes nothing if that fails, and refuses to write a PDF in which any
   character was dropped.
2. Upload `manuscript.docx` as the **Main Document**. Do not upload graphics
   separately at this stage: they belong inside the Word file.
3. Upload the three Supporting Information files and the Table of Contents graphic.
4. Article type: **Full Paper**.
5. Enter the ORCID `0009-0009-8654-110X`. Single author, add no co-author.
6. Paste or attach the cover letter. It carries the short justification of why the
   manuscript should appear in this journal, which the guidelines ask for.
7. **Disclose the Research Square preprint** if the form asks about prior posting. It
   is already stated in the cover letter.
8. **Hybrid: take the subscription route.** Do not accept any article publication
   charge. Wiley usually asks after acceptance, not at submission.
9. `docs/manuscript.md` is the working draft and carries a DRAFT banner. Never upload
   it.

If a computer-use agent is doing the clicking, `docs/submission-agent-prompt.md` holds
the prompt, the exact field values and the rule for resolving any mismatch between the
form and this checklist.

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
