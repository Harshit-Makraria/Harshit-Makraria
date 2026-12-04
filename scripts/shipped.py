"""Rebuild the 'Recently shipped' list: hand-written milestones + public repos that have a description."""
import json, os, re, urllib.request
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]; USER = "Harshit-Makraria"
SKIP = {USER, "hm-studio-media-uploads", "Alumniass"}
req = urllib.request.Request(f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=30&type=owner",
                             headers={"Accept": "application/vnd.github+json", **({"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}"} if os.environ.get("GITHUB_TOKEN") else {})})
items = json.loads((ROOT / "scripts/milestones.json").read_text())
for r in json.load(urllib.request.urlopen(req)):
    if r["fork"] or r["private"] or r["name"] in SKIP or not r.get("description"): continue
    d = r["description"].split(" — ")[0].split(". ")[0].rstrip(".")
    items.append({"date": r["pushed_at"][:10], "text": f'[{r["name"].capitalize()}]({r["html_url"]}): {d}'})
seen, rows = set(), []
for i in sorted(items, key=lambda x: x["date"], reverse=True):
    if i["text"] in seen: continue
    seen.add(i["text"]); rows.append(f'- `{i["date"]}` {i["text"]}')
block = "<!-- shipped:start -->\n" + "\n".join(rows[:5]) + "\n<!-- shipped:end -->"
p = ROOT / "README.md"; s = p.read_text()
p.write_text(re.sub(r"<!-- shipped:start -->.*?<!-- shipped:end -->", block, s, flags=re.S)); print("\n".join(rows[:5]))
