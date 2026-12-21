#!/usr/bin/env python3
"""Build the Neural Reality Inspire dataset from data/raw/*.json and data/orgs/*.json.

- Dedupes works by id, DOI and arXiv id (merging also / collections / images).
- Verifies papers (Crossref, arXiv abs page, PubMed) and videos; results cached in data/media_cache.json.
- Downloads every allowed image and video poster, resizes it to at most 800 px wide and stores it as
  assets/img/<hash>.webp, so the site never hotlinks and works from any base path. Dead images are dropped.
- Writes data/entries.json (full), data/entries.js (window.NRI, what the first screen needs), data/details.json,
  catalog.md, catalog.zh.md, llms.txt, llms-full.txt, sitemap.xml, robots.txt, data/dropped.json, data/leads.json; busts cache keys in index.html.

Usage: python3 tools/build_data.py [--recheck] [--offline]
"""
import hashlib
import io
import json
import logging
import re
import sys
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from difflib import SequenceMatcher
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from check_video import UA  # noqa: E402

logging.basicConfig(level=logging.INFO, format="%(message)s")
log = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
RAW, ORGS = D / "raw", D / "orgs"
CACHE, ADDED, UPDATES, OVERRIDES = D / "media_cache.json", D / "added.json", D / "updates.json", D / "overrides.json"
HIGHLIGHTS = D / "highlights.json"
IMG = ROOT / "assets" / "img"
MAX_W = 800


def _doi(p: dict) -> str:
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", (p or {}).get("doi", "").strip()).lower()


def _similar(a: str, b: str) -> float:
    norm = lambda s: re.sub(r"[^a-z0-9 ]", "", (s or "").lower())  # noqa: E731
    a, b = norm(a), norm(b)
    return 1.0 if a and b and (a in b or b in a) else SequenceMatcher(None, a, b).ratio()


def _video(v: dict | None) -> dict:
    from check_video import parse  # noqa: PLC0415
    v = dict(v or {})
    url = v.get("url", "")
    if not url:
        return {}
    plat, vid = parse(url)
    if plat:
        v["platform"], v["id"] = plat, vid
    elif re.search(r"\.(mp4|webm|mov)(\?|$)", url):
        v["platform"], v["id"] = "mp4", url
    else:
        return {}
    return v


def _check_mp4(url: str) -> dict:
    """Direct video file: ok when it answers with a video content type (used by check_video)."""
    try:
        req = urllib.request.Request(url, headers={**UA, "Range": "bytes=0-1"})
        with urllib.request.urlopen(req, timeout=20) as r:
            ctype = r.headers.get("Content-Type", "")
            ok = r.status in (200, 206) and (ctype.startswith("video/") or ctype == "application/octet-stream")
            return {"url": url, "ok": ok, "platform": "mp4", "id": url, "content_type": ctype}
    except Exception as e:  # noqa: BLE001
        return {"url": url, "ok": False, "platform": "mp4", "id": url, "error": str(e)}


def _img(x) -> dict:
    im = {"url": x} if isinstance(x, str) else dict(x or {})
    # arXiv HTML figures: https://arxiv.org/html/<id>/<id>vN/... is a 404; the real path drops the first <id>/
    im["url"] = re.sub(r"(arxiv\.org/html/)(\d{4}\.\d{4,5})/(\2v\d+/)", r"\1\3", im.get("url", ""))
    return im


def load() -> tuple[list, list, list, list]:
    works, leads, dropped, orgs = [], [], [], {}
    for f in sorted(RAW.glob("*.json")):
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            log.error("SKIP %s: invalid JSON (%s)", f.name, e)
            continue
        for w in d.get("works", []):
            works.append({**w, "video": _video(w.get("video")), "images": [_img(i) for i in w.get("images") or []], "batch": f.stem})
        leads += [{**x, "batch": f.stem} for x in d.get("leads", [])]
        dropped += [{**x, "batch": f.stem} for x in d.get("dropped", [])]
    for f in sorted(ORGS.glob("*.json")):
        try:
            d = json.loads(f.read_text())
        except json.JSONDecodeError as e:
            log.error("SKIP %s: invalid JSON (%s)", f.name, e)
            continue
        for o in d.get("orgs", []):
            if o.get("id"):
                cur = orgs.setdefault(o["id"], {})
                for k, v in o.items():
                    if v and not cur.get(k):
                        cur[k] = v
        dropped += [{**x, "batch": f.stem} for x in d.get("dropped", [])]
    return works, leads, dropped, list(orgs.values())


def dedupe(works: list) -> list:
    out, index = [], {}
    for w in works:
        p = w.get("paper") or {}
        keys = [f"id:{w.get('id')}"] + ([f"doi:{_doi(p)}"] if _doi(p) else []) + ([f"arxiv:{p['arxiv']}"] if p.get("arxiv") else [])
        cur = next((index[k] for k in keys if k in index and (k.startswith("id:") or _similar(index[k]["title"], w["title"]) > 0.8)), None)
        if cur is None:
            out.append(w)
            cur = w
        else:
            log.info("  merge duplicate %s (%s) -> %s (%s)", w["id"], w["batch"], cur["id"], cur["batch"])
            seen = {i["url"] for i in cur["images"]}
            cur["images"] = (cur["images"] + [i for i in w["images"] if i["url"] not in seen])[:4]
            cur["also"] = sorted(set(cur.get("also") or []) | set(w.get("also") or []) | ({w.get("field")} - {cur.get("field")}))
            cur["collections"] = list(dict.fromkeys((cur.get("collections") or []) + (w.get("collections") or [])))
            cur["groups"] = list(dict.fromkeys((cur.get("groups") or []) + (w.get("groups") or [])))
            for k, v in w.items():
                if v and not cur.get(k):
                    cur[k] = v
        for k in keys:
            index.setdefault(k, cur)
    return out


# ---------- verification ----------
def verify(works: list, orgs: list, cache: dict, recheck: bool) -> None:
    from check_media import check_arxiv, check_doi, check_pmid, transient  # noqa: PLC0415
    from check_video import check as check_video  # noqa: PLC0415
    jobs = {}
    for w in works:
        v, p = w["video"], w.get("paper") or {}
        if v.get("url"):
            jobs[f"video:{v['platform']}:{v['id']}"] = (check_video, v["url"])
        if _doi(p) and not _doi(p).startswith("10.48550/"):  # arXiv DataCite DOIs: verified via the arXiv id
            jobs[f"doi:{_doi(p)}"] = (check_doi, _doi(p))
        if p.get("arxiv"):
            jobs[f"arxiv:{p['arxiv']}"] = (check_arxiv, p["arxiv"])
        if p.get("pmid"):
            jobs[f"pmid:{p['pmid']}"] = (check_pmid, str(p["pmid"]))
    todo = {k: v for k, v in jobs.items() if recheck or not cache.get(k, {}).get("ok") or cache[k].get("unverified")}
    log.info("verifying %d ids/videos (%d cached)", len(todo), len(jobs) - len(todo))

    def run(item):
        key, (fn, arg) = item
        return key, fn(arg)

    # arXiv pages are rate-limited: run them serially, the rest in parallel
    ax = {k: v for k, v in todo.items() if k.startswith(("arxiv:", "pmid:"))}
    rest = {k: v for k, v in todo.items() if k not in ax}
    with ThreadPoolExecutor(max_workers=6) as ex:
        results = list(ex.map(run, rest.items()))
    results += [run(i) for i in ax.items()]
    for k, res in results:
        if transient(res):
            res = {**res, "ok": True, "unverified": True}
            log.warning("  unverified (transient): %s — %s", k, res.get("error"))
        cache[k] = res


def apply_checks(w: dict, cache: dict, problems: list) -> None:
    v = w["video"]
    if v.get("url"):
        res = cache.get(f"video:{v['platform']}:{v['id']}", {})
        if res.get("ok"):
            v["embeddable"] = res.get("embeddable", True)
            v["_poster"] = (f"https://i.ytimg.com/vi/{v['id']}/maxresdefault.jpg" if v["platform"] == "youtube" else "") or res.get("thumbnail") or ""
            v["_poster_alt"] = f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg" if v["platform"] == "youtube" else (res.get("thumbnail") or "")
            if not v.get("credit") and res.get("author"):
                v["credit"] = res["author"]
        else:
            problems.append({"id": w["id"], "what": "video", "url": v["url"], "error": res.get("error")})
            w["video"] = {}
    p = dict(w.get("paper") or {})
    for key, label in ((f"doi:{_doi(p)}" if _doi(p) and not _doi(p).startswith("10.48550/") else "", "doi"), (f"arxiv:{p.get('arxiv')}" if p.get("arxiv") else "", "arxiv"),
                       (f"pmid:{p.get('pmid')}" if p.get("pmid") else "", "pmid")):
        if not key:
            continue
        res = cache.get(key, {})
        if not res.get("ok"):
            problems.append({"id": w["id"], "what": label, "key": key, "error": res.get("error")})
            p.pop(label, None)
            continue
        if res.get("title") and _similar(res["title"], p.get("title") or w["title"]) < 0.5:
            problems.append({"id": w["id"], "what": f"{label}-title-mismatch", "key": key, "source_title": res["title"], "title": p.get("title") or w["title"]})
        if label == "doi":
            p["url"] = p.get("url") or res["url"]
            p["venue"] = p.get("venue") or res.get("venue", "")
        elif label == "arxiv":
            p["url"] = p.get("url") or res["url"]
        else:
            p["url"] = p.get("url") or res["url"]
    w["paper"] = p if p.get("url") else {}


# ---------- local images ----------
def _fetch(url: str) -> bytes:
    if url.startswith("local:"):
        return (ROOT / url[6:]).read_bytes()
    from check_media import _open  # noqa: PLC0415
    with _open(url, {"Accept": "image/webp,image/jpeg,image/png,image/gif;q=0.9,*/*;q=0.5"}, timeout=40) as r:
        return r.read(25_000_000)


def localize(url: str, cache: dict) -> dict | None:
    """Download, downscale to ≤ 800 px wide, save as WebP. Returns {src, w, h} or None. Cached by URL."""
    key = f"loc:{url}"
    hit = cache.get(key)
    if hit and hit.get("src") and (ROOT / hit["src"]).exists():
        return hit
    if hit and hit.get("failed") and not url.startswith("local:"):
        return None
    from PIL import Image  # noqa: PLC0415
    Image.MAX_IMAGE_PIXELS = 400_000_000
    try:
        raw = _fetch(url)
        im = Image.open(io.BytesIO(raw))
        im.seek(0)
        im = im.convert("RGBA") if im.mode in ("P", "LA", "RGBA") else im.convert("RGB")
        if im.mode == "RGBA":  # flatten transparency on white (figures are drawn for white paper)
            bg = Image.new("RGB", im.size, (255, 255, 255))
            bg.paste(im, mask=im.split()[3])
            im = bg
        if im.width < 120 or im.height < 80:
            raise ValueError(f"too small {im.size}")
        if im.width > MAX_W:
            im = im.resize((MAX_W, round(im.height * MAX_W / im.width)), Image.LANCZOS)
        name = hashlib.sha1(url.encode()).hexdigest()[:16] + ".webp"
        IMG.mkdir(parents=True, exist_ok=True)
        im.save(IMG / name, "WEBP", quality=78, method=5)
        res = {"src": f"assets/img/{name}", "w": im.width, "h": im.height}
    except Exception as e:  # noqa: BLE001
        res = {"failed": True, "error": f"{type(e).__name__}: {e}"}
    cache[key] = res
    return res if res.get("src") else None


def localize_all(works: list, orgs: list, cache: dict, problems: list) -> None:
    urls = set()
    for w in works:
        urls |= {i["url"] for i in w["images"] if i.get("url")}
        if w["video"].get("_poster"):
            urls |= {w["video"]["_poster"], w["video"]["_poster_alt"]} - {""}
    for o in orgs:
        if (o.get("image") or {}).get("url"):
            urls.add(o["image"]["url"])
    todo = [u for u in urls if not (cache.get(f"loc:{u}", {}).get("src") and (ROOT / cache[f"loc:{u}"]["src"]).exists())]
    log.info("images: %d (%d to download)", len(urls), len(todo))
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(lambda u: localize(u, cache), todo))
    for w in works:
        good = []
        for i in w["images"]:
            loc = localize(i["url"], cache)
            if loc:
                good.append({**i, **loc})
            else:
                problems.append({"id": w["id"], "what": "image", "url": i["url"], "error": cache.get(f"loc:{i['url']}", {}).get("error")})
        w["images"] = good
        v = w["video"]
        if v:
            loc = localize(v.pop("_poster", ""), cache) if v.get("_poster") else None
            alt = v.pop("_poster_alt", "")
            loc = loc or (localize(alt, cache) if alt else None)
            if loc:
                v["poster"], v["pw"], v["ph"] = loc["src"], loc["w"], loc["h"]
    for o in orgs:
        if (o.get("image") or {}).get("url"):
            loc = localize(o["image"]["url"], cache)
            if loc:
                o["image"] = {**o["image"], **loc}
            else:
                problems.append({"id": o["id"], "what": "org-image", "url": o["image"]["url"]})
                o.pop("image")


def stamp_added(works: list, today: str) -> list:
    ledger = json.loads(ADDED.read_text()) if ADDED.exists() else {}
    for w in works:
        w["added"] = ledger.setdefault(w["id"], today)
    ADDED.write_text(json.dumps(ledger, indent=0, ensure_ascii=False, sort_keys=True))
    notes = {n["date"]: n for n in (json.loads(UPDATES.read_text()) if UPDATES.exists() else [])}
    dates = sorted({w["added"] for w in works}, reverse=True)
    return [{**notes.get(d, {}), "date": d, "n": sum(w["added"] == d for w in works)} for d in dates]


CORE = ("id", "title", "year", "added", "field", "sub", "also", "kind", "status", "systems", "signals", "access", "collections",
        "groups", "authors", "idea_en", "idea_zh", "keywords", "featured", "date")


def write_split(data: dict) -> None:
    stamp = str(int(time.time()))
    core_w, det = [], {}
    for w in data["works"]:
        c = {k: w[k] for k in CORE if w.get(k)}
        if w.get("video"):
            c["video"] = {k: w["video"][k] for k in ("platform", "id", "url", "poster", "embeddable") if k in w["video"]}
        if w.get("images"):
            c["images"] = [{k: w["images"][0][k] for k in ("src", "w", "h")}]
        if w.get("paper"):
            c["paper"] = {k: w["paper"][k] for k in ("url", "venue") if w["paper"].get(k)}
        core_w.append(c)
        det[w["id"]] = {k: w[k] for k in ("description", "description_zh", "method", "method_zh", "note", "note_zh", "images", "paper",
                                          "video", "source_url", "code_url", "demo_url", "data_url", "date") if w.get(k)}
    orgs_core = [{**{k: o[k] for k in ("id", "name", "type", "fields", "amber") if o.get(k)}, **({"image": {"src": o["image"]["src"]}} if o.get("image") else {})} for o in data["orgs"]]
    core = {"generated": data["generated"], "taxonomy": data["taxonomy"], "updates": data["updates"], "highlights": data.get("highlights", []), "works": core_w,
            "orgs": orgs_core, "details": f"data/details.json?v={stamp}"}
    (D / "entries.js").write_text("window.NRI = " + json.dumps(core, ensure_ascii=False, separators=(",", ":")) + ";\n")
    (D / "details.json").write_text(json.dumps({"works": det, "orgs": data["orgs"]}, ensure_ascii=False, separators=(",", ":")))


def main() -> None:
    recheck, offline = "--recheck" in sys.argv, "--offline" in sys.argv
    tax = json.loads((D / "taxonomy.json").read_text())
    subs = {f["id"]: {s["id"] for s in f["subs"]} for f in tax["fields"]}
    works, leads, dropped_src, orgs = load()
    ov = json.loads(OVERRIDES.read_text()) if OVERRIDES.exists() else {}
    works = dedupe(works)
    works = [w for w in works if w["id"] not in set(ov.get("drop_works", []))]
    for w in works:
        w.update(ov.get("patch_works", {}).get(w["id"], {}))
    by_id = {w["id"]: w for w in works}
    for f in sorted((D / "media").glob("*.json")) if (D / "media").exists() else []:  # extra visuals found later
        for wid, m in json.loads(f.read_text()).items():
            w = by_id.get(wid)
            if not w:
                log.warning("media %s: unknown work %s", f.name, wid)
                continue
            seen = {i["url"] for i in w["images"]}
            w["images"] = (w["images"] + [_img(i) for i in m.get("images") or [] if _img(i)["url"] not in seen])[:4]
            if m.get("video") and not w["video"]:
                w["video"] = _video(m["video"])
    cache = json.loads(CACHE.read_text()) if CACHE.exists() else {}
    if not offline:
        verify(works, orgs, cache, recheck)
    problems, kept, dropped = [], [], []
    for w in works:
        if w.get("field") not in subs or w.get("sub") not in subs[w["field"]]:
            dropped.append({"id": w["id"], "why": f"unknown field/sub {w.get('field')}/{w.get('sub')}"})
            continue
        apply_checks(w, cache, problems)
        if w.get("kind") in ("paper", "review") and not w["paper"]:
            dropped.append({"id": w["id"], "why": "paper could not be verified"})
            continue
        w["also"] = [a for a in w.get("also") or [] if a in subs and a != w["field"]]
        kept.append(w)
    localize_all(kept, orgs, cache, problems)
    CACHE.write_text(json.dumps(cache, indent=0, ensure_ascii=False))
    org_ids = {o["id"] for o in orgs}
    for w in kept:
        w["groups"] = [g for g in w.get("groups") or [] if g in org_ids]
        w.pop("batch", None)
        if not w["video"]:
            w.pop("video")
    for o in orgs:
        o["n_works"] = sum(o["id"] in (w.get("groups") or []) for w in kept)
    kept.sort(key=lambda w: (-(w.get("featured") is True), -(w.get("year") or 0), w.get("date", ""), w["title"]))
    updates = stamp_added(kept, date.today().isoformat())
    orgs.sort(key=lambda o: (not o.get("amber"), o["name"].lower()))
    ids = {w["id"] for w in kept}
    hl = json.loads(HIGHLIGHTS.read_text())["items"] if HIGHLIGHTS.exists() else []
    for h in hl:
        if h["id"] not in ids:
            log.warning("highlight %s is not a built work: skipped", h["id"])
    highlights = [h for h in hl if h["id"] in ids]
    data = {"generated": date.today().isoformat(), "taxonomy": tax, "updates": updates, "highlights": highlights, "works": kept, "orgs": orgs}
    prev = {w["id"] for w in json.loads((D / "entries.json").read_text())["works"]} if (D / "entries.json").exists() else set()
    removed = sorted(prev - {w["id"] for w in kept})
    if removed:
        log.warning("works REMOVED since the last build (%d): %s", len(removed), removed[:20])
    (D / "entries.json").write_text(json.dumps(data, indent=1, ensure_ascii=False))
    write_split(data)
    (D / "leads.json").write_text(json.dumps(leads, indent=1, ensure_ascii=False))
    (D / "dropped.json").write_text(json.dumps({"build_dropped": dropped, "media_problems": problems, "research_dropped": dropped_src,
                                                "removed_since_last_build": removed}, indent=1, ensure_ascii=False))
    from markdown_export import catalog_md, llms_txt  # noqa: PLC0415
    (ROOT / "catalog.md").write_text(catalog_md(data, "en"))
    (ROOT / "catalog.zh.md").write_text(catalog_md(data, "zh"))
    (ROOT / "llms.txt").write_text(llms_txt(data))
    index = ROOT / "index.html"
    if index.exists():
        stamp = str(int(time.time()))
        index.write_text(re.sub(r'(assets/(?:app|i18n|export)\.(?:js|css)|data/entries\.js)(\?v=\d+)?"', rf'\1?v={stamp}"', index.read_text()))
        import prerender  # noqa: PLC0415  (static catalogue, SEO head, sitemap, robots, llms-full.txt)
        prerender.main()
    # prune images no longer referenced
    used = {w["video"]["poster"] for w in kept if w.get("video", {}).get("poster")} | {i["src"] for w in kept for i in w["images"]} \
        | {o["image"]["src"] for o in orgs if o.get("image")}
    for f in IMG.glob("*.webp") if IMG.exists() else []:
        if f"assets/img/{f.name}" not in used:
            f.unlink()
    vis = sum(bool(w["images"] or w.get("video")) for w in kept)
    log.info("works=%d (visual %d = %.0f%%, video %d, images %d, paper %d) orgs=%d (image %d) dropped=%d media_problems=%d",
             len(kept), vis, 100 * vis / max(1, len(kept)), sum(bool(w.get("video")) for w in kept), sum(bool(w["images"]) for w in kept),
             sum(bool(w["paper"]) for w in kept), len(orgs), sum(bool(o.get("image")) for o in orgs), len(dropped), len(problems))
    log.info("by field: %s", " ".join(f"{f}={sum(w['field'] == f for w in kept)}" for f in subs))


if __name__ == "__main__":
    main()
