"""Fetch index (directory landing) pages via docs.github.com API article endpoint."""
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
OUT = ROOT / "docs-zh"
UA = {"User-Agent": "Mozilla/5.0 copilot-docs-zh-fetch"}


def fetch(url, timeout=45):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return resp.read()


def main():
    failed = json.loads((ROOT / "fetch_failures.json").read_text(encoding="utf-8"))
    index_paths = [p for p, _ in failed if p.split("/")[-1] == "index"]
    print(f"index pages to fetch: {len(index_paths)}", flush=True)
    ok = fail = 0
    still = []
    for p in index_paths:
        dest = OUT / (p + ".md")
        # p ends with "/index"; the API pathname is the directory itself
        api_path = p[:-len("/index")] if p.endswith("/index") else p
        url = f"https://docs.github.com/api/article/body?pathname=/zh/{api_path}"
        try:
            text = fetch(url).decode("utf-8")
            if not text.lstrip().startswith("#"):
                raise ValueError("unexpected content")
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8")
            ok += 1
            if ok % 25 == 0:
                print(f"  fetched {ok}/{len(index_paths)}", flush=True)
        except Exception as e:
            fail += 1
            still.append((p, str(e)))
            if fail <= 10:
                print(f"  FAIL {p}: {e}", flush=True)
            time.sleep(0.3)
    (ROOT / "fetch_index_failures.json").write_text(
        json.dumps(still, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"Done. index fetched={ok} failed={fail}", flush=True)


if __name__ == "__main__":
    main()
