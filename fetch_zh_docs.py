"""Fetch the official Chinese Copilot docs from docs.github.com.

Paths come from github/docs tree (content/copilot/**/*.md -> /zh/copilot/**/*.md).
Official endpoint: https://docs.github.com/zh/<article-path>.md
Resumable: skips files already downloaded with non-trivial size.
"""
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs-zh"
TREE_CACHE = ROOT / "copilot_paths.json"
BASE = "https://docs.github.com/zh/"
UA = {"User-Agent": "Mozilla/5.0 copilot-docs-zh-fetch"}


def fetch(url, timeout=45):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def get_paths():
    if TREE_CACHE.exists():
        return json.loads(TREE_CACHE.read_text(encoding="utf-8"))
    url = "https://api.github.com/repos/github/docs/git/trees/main?recursive=1"
    raw = fetch(url, timeout=90)
    tree = json.loads(raw)
    paths = [
        t["path"][len("content/"):-3]  # copilot/xxx
        for t in tree["tree"]
        if t["path"].startswith("content/copilot/")
        and t["type"] == "blob"
        and t["path"].endswith(".md")
    ]
    TREE_CACHE.write_text(json.dumps(paths, ensure_ascii=False, indent=2), encoding="utf-8")
    return paths


def main():
    paths = get_paths()
    print(f"Total articles: {len(paths)}", flush=True)
    ok = skip = fail = 0
    failed = []
    for i, p in enumerate(paths, 1):
        dest = OUT / (p + ".md")
        if dest.exists() and dest.stat().st_size > 200:
            skip += 1
            continue
        url = BASE + p + ".md"
        try:
            raw = fetch(url)
            text = raw.decode("utf-8")
            if text.lstrip().startswith("<!DOCTYPE html"):
                raise ValueError("got HTML instead of markdown")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8")
            ok += 1
            if ok % 25 == 0:
                print(f"  fetched {ok}, skipped {skip}, failed {fail}", flush=True)
        except Exception as e:
            fail += 1
            failed.append((p, str(e)))
            if fail <= 10:
                print(f"  FAIL {p}: {e}", flush=True)
            time.sleep(0.3)
    (ROOT / "fetch_failures.json").write_text(
        json.dumps(failed, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Done. fetched={ok} skipped={skip} failed={fail}", flush=True)


if __name__ == "__main__":
    main()
