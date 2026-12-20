"""List every link in plan/research-log.md and say where it lands in the site data.

Matches on normalised URL, DOI, arXiv id or YouTube id against all works and orgs.
Writes plan/amber-coverage.json (private).
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
log = (ROOT / "plan/research-log.md").read_text()
urls = []
for u in re.findall(r"https?://[^\s)\]>\"'`|，。、]+", log):
    u = u.rstrip(".,;:")
    if u not in urls:
        urls.append(u)

def norm(u):
    u = u.lower().split("#")[0]
    u = re.sub(r"[?&]utm_[^&]*", "", u)
    u = re.sub(r"^https?://(www\.)?", "", u).rstrip("/").removesuffix(".html")
    return u

def keys(u):
    k = {norm(u)}
    m = re.search(r"arxiv\.org/(?:abs|pdf|html)/(\d{4}\.\d{4,5})", u)
    if m: k.add("arxiv:" + m.group(1))
    m = re.search(r"(10\.\d{4,9}/[^\s?#]+)", u)
    if m: k.add("doi:" + m.group(1).lower().rstrip("/").removesuffix(".pdf").removesuffix("/full"))
    m = re.search(r"(?:youtu\.be/|v=)([\w-]{11})", u)
    if m: k.add("yt:" + m.group(1))
    m = re.search(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", u)
    if m: k.add("pmid:" + m.group(1))
    m = re.search(r"biorxiv\.org/content/(10\.1101/[\d.]+)", u)
    if m: k.add("doi:" + m.group(1))
    return k

idx = {}
def add(k, who):
    idx.setdefault(k, set()).add(who)

def walk(obj, who):
    if isinstance(obj, dict):
        for kk, v in obj.items():
            if kk == "doi" and isinstance(v, str): add("doi:" + v.lower(), who)
            elif kk == "arxiv" and isinstance(v, str): add("arxiv:" + v.split("v")[0], who)
            elif kk == "pmid" and v: add("pmid:" + str(v), who)
            walk(v, who)
    elif isinstance(obj, list):
        for v in obj: walk(v, who)
    elif isinstance(obj, str) and obj.startswith("http"):
        for k in keys(obj): add(k, who)

data = json.loads((ROOT / "data/entries.json").read_text())
details = json.loads((ROOT / "data/details.json").read_text())
for w in data["works"]:
    walk(w, w["id"]); walk(details.get(w["id"], {}), w["id"])
for o in data.get("orgs", []):
    walk(o, "org:" + o["id"])

dropped = json.loads((ROOT / "data/dropped.json").read_text())["research_dropped"]
dk = {}
for r in dropped:
    if r.get("url"):
        for k in keys(r["url"]): dk.setdefault(k, r)

out = []
for u in urls:
    hit = set()
    for k in keys(u): hit |= idx.get(k, set())
    rec = {"url": u, "in": sorted(hit)}
    if not hit:
        for k in keys(u):
            if k in dk: rec["dropped"] = dk[k]["why_dropped"]; break
    out.append(rec)
(ROOT / "plan/amber-coverage.json").write_text(json.dumps(out, ensure_ascii=False, indent=1))
miss = [r for r in out if not r["in"]]
print(f"links {len(out)}  covered {len(out)-len(miss)}  not-matched {len(miss)}")
for r in miss: print(" -", r["url"], "|", r.get("dropped", ""))
