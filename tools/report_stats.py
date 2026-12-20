"""Print the numbers for plan/build-report-v2.md (fields, subfields, visuals, collections) as Markdown."""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
d = json.loads((ROOT / "data/entries.json").read_text())
tax = d["taxonomy"]; W = d["works"]
vis = lambda w: bool(w.get("images") or w.get("video"))
print(f"- Works: **{len(W)}**; with a real image or video: **{sum(map(vis, W))}** ({100*sum(map(vis, W))/len(W):.1f}%); "
      f"video: {sum(1 for w in W if w.get('video'))}; with a paper: {sum(1 for w in W if w.get('paper'))}")
st = Counter(w.get("status") for w in W)
print(f"- Status: peer-reviewed {st['peer-reviewed']}, preprint {st['preprint']}, other {st['other']}")
col = Counter(c for w in W for c in (w.get("collections") or []))
print(f"- Collections: Amber's list {col['amber']}, Digital Neural Transfer {col['dnt']}, start-here {col['start']}")
o = d["orgs"]
print(f"- Groups & people: {len(o)} ({sum(1 for x in o if (x.get('image') or {}).get('src'))} with image; "
      f"Amber's list {sum(1 for x in o if x.get('amber'))})\n")
print("| Field | Works | Visual | Subfields (works) |\n|---|---:|---:|---|")
for f in tax["fields"]:
    ws = [w for w in W if w["field"] == f["id"]]
    subs = ", ".join(f"{s['en']} {sum(1 for w in ws if w['sub'] == s['id'])}" for s in f["subs"])
    print(f"| {f['en']} | {len(ws)} | {sum(map(vis, ws))} | {subs} |")
