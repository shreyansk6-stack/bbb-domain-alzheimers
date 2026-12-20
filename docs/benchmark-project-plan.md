# Project plan: a contamination-controlled BBB evaluation benchmark

**Status: draft for discussion, 2026-12-20. Nothing here is decided and no code has
been written.** This is the follow-on project proposed after the BBB applicability-domain
paper collected three desk rejections. React to it before anything gets built.

## The gap this fills, in one paragraph

§3.7 of the audit paper establishes something stronger than it is currently credited
for: **there is no public BBB predictor that can be evaluated against B3DB without
contamination, and no uncontaminated public ground truth to use instead.** B3clf is
trained on B3DB directly. B3DB itself was compiled from 50 published sources, which is
the same literature pool every other public BBB model draws from. So when a screening
pipeline reports that its brain-penetration filter is 85% accurate, nobody can say
whether that number is prediction or recall. The audit paper documents the problem and
stops there, because fixing it was out of scope. Fixing it is this project.

## What gets built

A BBB evaluation set where, for every compound, you can answer "has this tool already
seen this?" The mechanism is provenance plus time, not cleverness.

1. **Provenance tracking.** Every compound in the reference set is traced to the primary
   publication its measured BBB value came from, with that paper's date. B3DB records its
   50 source compilations; those have to be walked back to primary measurements.
2. **Tool inventory with freeze dates.** For each public BBB predictor, record what it was
   trained on and when that training set was fixed. Some publish their training data
   (B3clf: B3DB). Some do not (web servers such as LightBBB). Both outcomes are recorded;
   "training data not disclosed, cannot be audited" is a finding, not a failure.
3. **Per-tool clean subsets.** For a tool frozen at date D, the provably-unseen subset is
   the compounds whose primary measurement was published after D and which do not appear
   in any disclosed training set. Structure matching at several strictnesses, exact
   InChIKey, parent after salt stripping, Bemis-Murcko scaffold, and Tanimoto nearest
   neighbour, because near-duplicates leak almost as much as duplicates.
4. **New measurements, curated forward.** The clean subsets will start small. The real
   work of the project is extending them by curating BBB measurements published after
   B3DB's freeze, from primary literature, into the same schema.
5. **The applied half.** The 793 domain-constrained designs scored by each tool, with
   domain membership and clean-set status flagged, carried over from the audit paper.

## Why this cannot come back null

There is no effect being estimated, so there is no effect to fail to find. The deliverable
is the dataset plus the code that regenerates it and extends it to a new tool. Three
headline numbers fall out of building it, and all three are reportable whatever they turn
out to be:

- How many compounds are provably unseen per tool.
- How far each tool's reported accuracy moves when it is re-scored on only those compounds.
- How many public tools cannot be audited at all because their training data is undisclosed.

The second of those is the one that could be striking. If a tool's accuracy drops sharply
on compounds it provably has not seen, that is a significant result about the field, and
it is positive in the sense of being a measurement rather than a shrug.

## Honest risks

- **The clean subsets may be too small to re-score anything meaningfully.** This is the
  main risk and it is the same wall the audit paper hit. The difference is that here the
  fix is curation effort rather than better statistics, and the benchmark is publishable
  at its size whatever that size is. Mitigation: decide a minimum useful N before curating,
  not after.
- **Walking 50 compilations back to primary sources is slow.** It may be the bulk of the
  project. Scope control: do it properly for the compounds that matter, which is the
  post-freeze candidates, rather than for all of B3DB.
- **Undisclosed training data caps what can be said about commercial and web-server tools.**
  Accept this, report it, and do not speculate.

## Venues

These publish datasets and benchmarks and do not gate on novelty or excitement, which is
exactly the filter the audit paper kept failing.

| venue | type | notes |
| --- | --- | --- |
| *Scientific Data* | Data Descriptor | built for this; judged on rigour and reuse value, not impact |
| *Journal of Cheminformatics* | Database / Software | rejected the audit on breadth, but publishes resources routinely |
| *Digital Discovery* (RSC) | Full paper | APC around GBP 2,100 with a waiver policy; check Davidson's agreement |

## Open questions for SK

1. **Separate repository, or a second paper from this one?** The code reuse is heavy
   (curation, AD machinery, the design set). Leaning separate repo that imports this one
   as a dependency, so the audit paper's gate stays frozen.
2. **How much new curation are you willing to do?** This sets the scope more than any
   other choice. A benchmark of a few hundred clean compounds is a different paper from
   one of a few thousand.
3. **Is this a solo paper again, or does El Bejjani or another advisor come in?** A
   resource paper with an advisor on it is easier to place.
4. **Pre-register again?** There is no hypothesis to pre-register, but the curation rules
   and the inclusion criteria should be frozen before curation starts, for the same reason.
5. **Timeline.** What else is live in the spring, and what does this have to fit around?
