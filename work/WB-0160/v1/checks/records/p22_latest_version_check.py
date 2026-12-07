"""Bounded primary version-history check; no manuscript/source-proof edits."""
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from hashlib import sha256
from html import unescape
from pathlib import Path
import json
import re
import urllib.request

BASE = Path(__file__).resolve().parents[2]
OUT = BASE / "audit_work/records/p22_latest_version_check.json"
CACHE = BASE / "tmp/p22_novelty_sources"
ITEMS = [
    ("Luo", "2606.31341", "v2"),
    ("Hjelle", "2506.11910", "v1"),
    ("Viehmann-Wedhorn", "2506.01740", "v1"),
    ("Pappas-Rapoport", "0811.1170", "v1"),
]


def fetch(item):
    author, identifier, inspected = item
    url = f"https://arxiv.org/abs/{identifier}"
    start = datetime.now(timezone.utc).isoformat()
    try:
        request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(request, timeout=30) as response:
            raw = response.read()
            final_url = response.url
        path = CACHE / (identifier + "_abs.html")
        path.write_bytes(raw)
        plain = unescape(re.sub(r"<[^>]+>", " ", raw.decode()))
        plain = re.sub(r"\s+", " ", plain)
        history = plain.split("Submission history", 1)[1].split("Full-text links:", 1)[0].strip()
        versions = re.findall(r"\[(v\d+)\]", history)
        latest = versions[-1] if versions else None
        return {"work": author, "identifier": identifier, "url": url,
                "final_url": final_url, "checked_utc": start,
                "bytes": len(raw), "sha256": sha256(raw).hexdigest(),
                "raw_path": str(path.relative_to(BASE)), "submission_history": history,
                "inspected_version": inspected, "latest_listed_version": latest,
                "newer_listed_version": latest != inspected,
                "comparison_result": "No newer listed version; previously read statements remain the latest arXiv version." if latest == inspected else "Requires follow-up before making a latest-version statement."}
    except Exception as error:
        return {"work": author, "url": url, "checked_utc": start,
                "error": f"{type(error).__name__}: {error}"}


if __name__ == "__main__":
    CACHE.mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(max_workers=4) as pool:
        records = list(pool.map(fetch, ITEMS))
    result = {"created_utc": datetime.now(timezone.utc).isoformat(),
              "scope": "Only the four specifically requested arXiv version histories; no claim about author websites or unlisted revisions.",
              "web_reader": {"Hjelle": "turn153073249view1", "Viehmann-Wedhorn": "turn153073249view2", "Pappas-Rapoport": "turn153073249view3", "Luo": "Reader returned an error; direct primary abstract-page retrieval succeeded."},
              "records": records}
    OUT.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({"output": str(OUT), "versions": [{k: r.get(k) for k in ["work", "latest_listed_version", "newer_listed_version", "error"]} for r in records]}, ensure_ascii=False))
