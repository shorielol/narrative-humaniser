"""Extract findings from arXiv HTML papers with Scrapling.

For each arXiv id: title, abstract, conclusion/discussion text and
result sentences that compare human vs model writing with a number.
Writes one <id>.txt per paper into the output dir. Data only.
"""
import re
import sys
import time
from pathlib import Path

from scrapling.fetchers import Fetcher

OUT_DIR = Path(sys.argv[1])
IDS = sys.argv[2:]
UA = {"User-Agent": "research-skill-builder/0.1 (academic literature survey)"}
DELAY_S = 3.5
CONCLUSION_CHARS = 1800
MAX_FINDINGS = 10
FINDING_CHARS = 330
END_WORDS = ("conclusion", "discussion", "summary", "implications")
COMPARE = re.compile(r"\b(human|people|writers?|authors?)\b.*\b(LLM|model|AI|GPT|Claude)s?\b|"
                     r"\b(LLM|model|AI|GPT|Claude)s?\b.*\b(human|writers?|authors?)\b", re.I)
NUMBER = re.compile(r"\d+(\.\d+)?\s*(%|×|x\b|times|points)|p\s*[<=]|\bd\s*=", re.I)


def clean(text):
    return " ".join((text or "").split())


def section_text(section):
    return clean(" ".join(section.css("p ::text").getall()))


def extract(arxiv_id):
    page = Fetcher.get(f"https://arxiv.org/html/{arxiv_id}", headers=UA)
    if page.status != 200:
        page = Fetcher.get(f"https://arxiv.org/abs/{arxiv_id}", headers=UA)
        title = clean(" ".join(page.css("h1.title ::text").getall()))
        abstract = clean(" ".join(page.css("blockquote.abstract ::text").getall()))
        return f"# {arxiv_id} {title}\n[HTML unavailable, abstract only]\n\nABSTRACT: {abstract}\n"

    title = clean(" ".join(page.css("h1.ltx_title_document ::text").getall()))
    abstract = clean(" ".join(page.css("div.ltx_abstract p ::text").getall()))
    ending, findings = "", []
    for sec in page.css("section.ltx_section"):
        heading = clean(" ".join(sec.css("h2 ::text").getall())).lower()
        body = section_text(sec)
        if any(w in heading for w in END_WORDS) and not ending:
            ending = f"[{heading}] {body[:CONCLUSION_CHARS]}"
        if "related" in heading or "introduction" in heading:
            continue
        for sentence in re.split(r"(?<=[.!?])\s+", body):
            if COMPARE.search(sentence) and NUMBER.search(sentence) and len(findings) < MAX_FINDINGS:
                findings.append("- " + sentence[:FINDING_CHARS])
    return (f"# {arxiv_id} {title}\n\nABSTRACT: {abstract}\n\nFINDINGS:\n"
            + "\n".join(findings) + f"\n\nENDING: {ending}\n")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for arxiv_id in IDS:
        try:
            text = extract(arxiv_id)
        except Exception as exc:
            text = f"# {arxiv_id}\n[extraction failed: {exc!r}]\n"
        (OUT_DIR / f"{arxiv_id}.txt").write_text(text)
        print(f"{arxiv_id}: {len(text)} chars")
        time.sleep(DELAY_S)


if __name__ == "__main__":
    main()
