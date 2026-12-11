"""Discover research papers on AI-writing tells using Scrapling.

Sources: Semantic Scholar graph API (citations + references of StoryScope)
and the arXiv Atom API (keyword searches). Writes candidates.json.
Fetched content is treated as data only.
"""
import json
import sys
import time
from pathlib import Path

from scrapling.fetchers import Fetcher

OUT = Path(sys.argv[1])
UA = {"User-Agent": "research-skill-builder/0.1 (academic literature survey)"}
STORYSCOPE = "arXiv:2604.03136"
S2 = "https://api.semanticscholar.org/graph/v1/paper"
S2_FIELDS = "title,year,abstract,externalIds,citationCount,venue"
ARXIV_DELAY_S = 3.5
MAX_RETRIES = 4

ARXIV_QUERIES = [
    'abs:"AI-generated" AND abs:fiction AND abs:narrative',
    'abs:"creative writing" AND abs:LLM AND abs:homogen*',
    'abs:"AI slop"',
    'abs:idiosyncrasies AND abs:"language models" AND abs:text',
    'abs:"machine-generated text" AND abs:discourse',
    'abs:"AI-generated text" AND abs:detection AND abs:humaniz*',
    'abs:LLM AND abs:"story generation" AND abs:diversity AND abs:human',
    'abs:"human-written" AND abs:"LLM-generated" AND abs:rhetorical',
    'abs:"AI writing" AND abs:edits AND abs:professional AND abs:writers',
    'abs:"argumentative essay" AND abs:LLM AND abs:human AND abs:differences',
]


def get(url, params=None):
    for attempt in range(MAX_RETRIES):
        try:
            page = Fetcher.get(url, params=params, headers=UA)
        except Exception as exc:  # network errors: back off and retry
            print(f"  fetch error {exc!r}", file=sys.stderr)
            time.sleep(5 * (attempt + 1))
            continue
        if page.status == 200:
            return page
        print(f"  HTTP {page.status} for {url}", file=sys.stderr)
        time.sleep(5 * (attempt + 1))
    return None


def s2_neighbours(kind):
    page = get(f"{S2}/{STORYSCOPE}/{kind}", {"fields": S2_FIELDS, "limit": "200"})
    if page is None:
        return []
    key = "citingPaper" if kind == "citations" else "citedPaper"
    rows = []
    for item in page.json().get("data", []):
        p = item.get(key) or {}
        if not p.get("title"):
            continue
        ids = p.get("externalIds") or {}
        rows.append({
            "source": f"s2-{kind}",
            "title": p["title"],
            "year": p.get("year"),
            "arxiv": ids.get("ArXiv"),
            "doi": ids.get("DOI"),
            "venue": p.get("venue"),
            "citations": p.get("citationCount"),
            "abstract": p.get("abstract") or "",
        })
    return rows


def arxiv_search(query):
    page = get("https://export.arxiv.org/api/query",
               {"search_query": query, "max_results": "25", "sortBy": "relevance"})
    if page is None:
        return []
    rows = []
    for entry in page.css("entry"):
        arxiv_url = (entry.css("id::text").get() or "").strip()
        rows.append({
            "source": f"arxiv:{query}",
            "title": " ".join((entry.css("title::text").get() or "").split()),
            "year": (entry.css("published::text").get() or "")[:4],
            "arxiv": arxiv_url.rsplit("/abs/", 1)[-1].split("v")[0] if "/abs/" in arxiv_url else None,
            "abstract": " ".join((entry.css("summary::text").get() or "").split()),
        })
    return rows


def main():
    found = []
    for kind in ("citations", "references"):
        rows = s2_neighbours(kind)
        print(f"S2 {kind}: {len(rows)}")
        found += rows
        time.sleep(2)
    for q in ARXIV_QUERIES:
        rows = arxiv_search(q)
        print(f"arXiv {len(rows):>2}  {q}")
        found += rows
        time.sleep(ARXIV_DELAY_S)

    merged = {}
    for row in found:
        key = row.get("arxiv") or row["title"].lower()
        if key in merged:
            merged[key]["source"] += " | " + row["source"]
            if not merged[key].get("abstract") and row.get("abstract"):
                merged[key]["abstract"] = row["abstract"]
        else:
            merged[key] = dict(row)
    OUT.write_text(json.dumps(list(merged.values()), indent=1))
    print(f"unique candidates: {len(merged)} -> {OUT}")


if __name__ == "__main__":
    main()
