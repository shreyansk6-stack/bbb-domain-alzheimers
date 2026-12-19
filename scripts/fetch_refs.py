"""Fetch authoritative metadata for every reference, for the ADMET and DMPK style.

That style needs what the current list does not carry: every author, initials
before surname, the full journal title, and a page range. Crossref is the source,
keyed on the DOI already verified in this project on 2026-11-21.

Each record's Crossref title is compared with the title in the manuscript, and a
mismatch is reported rather than silently accepted, because a wrong DOI would
otherwise rewrite a reference into a different paper.

Writes results/admet_references.json. Changes nothing in the manuscript.

Usage: ./env/bin/python -I scripts/fetch_refs.py   (run from the repo root)
"""
import html
import json
import re
import sys
import time
import urllib.request

UA = "cheminformatics-literature-review/1.0"

src = open("docs/manuscript.md", encoding="utf-8").read()
block = src.split("## References\n\n", 1)[1].strip()
entries = [ln for ln in block.split("\n") if re.match(r"^\d+\. ", ln)]
print(f"{len(entries)} reference lines parsed")


def detag(s):
    """Crossref returns MathML and HTML markup, entities and curly quotes."""
    s = re.sub(r"<[^>]+>", "", s or "")
    s = html.unescape(s)
    s = s.replace("\u2019", "'").replace("\u2018", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    return re.sub(r"\s+", " ", s).strip()


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", detag(s).lower()).strip()


def earliest_year(cr):
    """The earliest year Crossref records for the item.

    An advance article carries a future issue year: the RSC entry for one
    reference here is dated 2027 while the paper has been readable since 2026.
    Citing a year later than the submission date would be wrong on its face, so
    the earliest of the issued, online and print dates is used.
    """
    years = []
    for key in ("issued", "published-online", "published-print", "created"):
        parts = (cr.get(key) or {}).get("date-parts") or []
        if parts and parts[0] and parts[0][0]:
            years.append(parts[0][0])
    return min(years) if years else None


def crossref(doi):
    url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=40) as fh:
        return json.load(fh)["message"]


out = []
problems = []
for line in entries:
    num = int(line.split(".", 1)[0])
    rest = line.split(". ", 1)[1]
    m = re.search(r"doi:(\S+)$", rest)
    # the manuscript title is the sentence before the italic journal name
    mt = re.match(r"^(.*?)\.\s+\*", rest)
    man_title = (mt.group(1) if mt else rest)[:200]

    rec = {"n": num, "manuscript_line": rest, "doi": m.group(1) if m else None}
    if not m:
        rec["status"] = "no DOI; handled by hand"
        out.append(rec)
        print(f"  [{num}] no DOI: {man_title[:60]}")
        continue

    try:
        cr = crossref(m.group(1))
    except Exception as exc:                                  # noqa: BLE001
        rec["status"] = f"crossref failed: {exc}"
        problems.append(f"[{num}] {exc}")
        out.append(rec)
        print(f"  [{num}] FAILED {exc}")
        time.sleep(1)
        continue

    authors = []
    for a in cr.get("author", []) or []:
        given = a.get("given", "")
        inits = "".join(f"{p[0]}." for p in re.split(r"[\s\-]+", given) if p)
        fam = a.get("family") or a.get("name") or ""
        authors.append(f"{inits} {fam}".strip())

    cr_title = detag((cr.get("title") or [""])[0])
    rec.update(
        authors=authors,
        title=cr_title,
        journal=detag((cr.get("container-title") or [""])[0]),
        volume=cr.get("volume"),
        page=cr.get("page"),
        article_number=cr.get("article-number"),
        year=earliest_year(cr),
        status="ok",
    )
    # guard: does Crossref describe the same paper the manuscript cites? The
    # manuscript line carries authors, title and journal, so the test is whether
    # the Crossref title appears inside it, not how far the two overlap.
    contained = norm(cr_title) in norm(rest)
    rec["title_contained"] = contained
    if not contained:
        rec["status"] = "TITLE MISMATCH"
        problems.append(f"[{num}] Crossref title is not in the manuscript line\n"
                        f"      manuscript: {rest[:120]}\n"
                        f"      crossref  : {cr_title}")
    if not rec["page"] and not rec["article_number"]:
        rec["status"] = "no pages"
        problems.append(f"[{num}] no page range or article number in Crossref; "
                        "the reference will be emitted without one")
    out.append(rec)
    print(f"  [{num}] {len(authors)} authors, v{rec['volume']} "
          f"p{rec['page'] or rec['article_number']} ({rec['year']}) "
          f"title ok: {contained}")
    time.sleep(0.6)

json.dump({"fetched": time.strftime("%Y-%m-%d"), "records": out},
          open("results/admet_references.json", "w"), indent=1)
print(f"\nwrote results/admet_references.json")
if problems:
    print(f"\n{len(problems)} thing(s) need a decision:")
    for p in problems:
        print("  -", p)
    sys.exit(1)
print("no problems")
