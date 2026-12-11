"""Fetch all Copilot docs from github/docs via GitHub API (unauthenticated)."""
import base64
import json
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).parent
API = "https://api.github.com"
TREE_URL = f"{API}/repos/github/docs/git/trees/main?recursive=1"


def get_json(url):
    req = urllib.request.Request(url, headers={"User-Agent": "copilot-docs-zh-fetch"})
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.load(resp)


def main():
    print("Fetching tree...")
    tree = get_json(TREE_URL)
    files = [
        t for t in tree["tree"]
        if t["path"].startswith("content/copilot/")
        and t["type"] == "blob"
        and t["path"].endswith(".md")
    ]
    print(f"Found {len(files)} markdown files")

    done = 0
    for t in files:
        rel = t["path"]
        dest = ROOT / "source" / rel
        if dest.exists() and dest.stat().st_size == t.get("size", -1):
            done += 1
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        try:
            data = get_json(f"{API}/repos/github/docs/contents/{rel}")
            content = data.get("content", "")
            if data.get("encoding") == "base64":
                raw = base64.b64decode(content)
            else:
                raw = content.encode("utf-8")
            dest.write_bytes(raw)
            done += 1
            if done % 50 == 0:
                print(f"  {done}/{len(files)}")
        except Exception as e:
            print(f"FAIL {rel}: {e}")
            time.sleep(1)
    print(f"Done: {done}/{len(files)}")


if __name__ == "__main__":
    main()
