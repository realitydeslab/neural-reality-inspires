"""SEO / GEO prerender for Neural Reality Inspire.

Reads data/entries.json (and the English/Chinese masthead text from assets/i18n.js) and writes:
  index.html   head metadata between <!-- seo:start/end --> (title, description, canonical, Open Graph, Twitter, JSON-LD),
               the masthead <h1> and lede, and a static catalogue between <!-- static:start/end --> (every field,
               sub-field and work, then groups & people) so crawlers that do not run JavaScript see the content.
               app.js hides it on load (it is a .view; render() switches views), so the interactive site is unchanged.
  sitemap.xml, robots.txt, llms-full.txt (the English catalog).
Run by tools/build_data.py after every build; also on its own: python3 tools/prerender.py
"""
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://neural.reality.design"
URL = SITE + "/"
NAME = "Neural Reality Inspire"
LAB = {"@type": "Organization", "@id": "https://reality.design/#org", "name": "Reality Design Lab", "url": "https://reality.design"}
SCHOLARLY = {"paper", "review"}
AI_BOTS = ["Googlebot", "Bingbot", "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User",
           "PerplexityBot", "Perplexity-User", "Google-Extended", "Applebot", "Applebot-Extended", "CCBot", "DuckDuckBot"]

e = lambda s: html.escape(str(s or ""), quote=True)  # noqa: E731


def i18n(lang: str, key: str) -> str:
    js = (ROOT / "assets/i18n.js").read_text()
    block = js.split(f"\n  {lang}: {{", 1)[1]
    return json.loads(re.search(rf'\n    {key}: ("(?:[^"\\]|\\.)*")', block).group(1))


def label(pairs: list, key: str) -> str:
    return next((p[1] for p in pairs if p[0] == key), key)


def facts(d: dict) -> dict:
    w = d["works"]
    return {"n": len(w), "papers": sum(bool(x.get("paper")) for x in w), "pre": sum(x.get("status") == "preprint" for x in w),
            "orgs": len(d["orgs"]), "fields": len([f for f in d["taxonomy"]["fields"] if any(x["field"] == f["id"] for x in w)]),
            "date": d["generated"]}


def about_text(f: dict) -> str:
    return (f"{NAME} is a bilingual (English / Simplified Chinese), illustrated map of neural representation across animal brains, "
            f"human neuroscience and AI models, compiled by Reality Design Lab. It lists {f['n']} works in {f['fields']} fields "
            f"({f['papers']} with papers, {f['pre']} of them preprints) and {f['orgs']} groups, people, resources and venues; "
            f"last updated {f['date']}. Every entry was checked against its source (arXiv, Crossref, PubMed or the work's own page) "
            "and is marked peer-reviewed or preprint, invasive or non-invasive.")


def cite_text(f: dict) -> str:
    return f"Reality Design Lab. {NAME}: a map of neural representation in brains and AI models. {SITE} (updated {f['date']})."


def description(f: dict) -> str:
    return (f"A bilingual, illustrated map of neural representation in brains and AI models: {f['n']} verified works on decoding, "
            "BCIs, brain–model alignment and more. By Reality Design Lab.")


def work_url(w: dict) -> str:
    return (w.get("paper") or {}).get("url") or w.get("source_url") or f"{URL}#w={w['id']}"


def jsonld(d: dict, f: dict) -> str:
    items = []
    for i, w in enumerate(d["works"], 1):
        it = {"@type": "ScholarlyArticle" if w.get("kind") in SCHOLARLY else "CreativeWork", "name": w["title"], "url": work_url(w)}
        if w.get("year"):
            it["dateCreated"] = str(w["year"])
        if w.get("authors"):  # short: the full author lists are in the static HTML and the catalogs
            names = [n for n in (re.sub(r"\s*(…|et al\b|\().*$", "", a).strip() for a in w["authors"].split(",")) if n and not re.search(r"\d", n)]
            if w.get("kind") in SCHOLARLY:
                it["author"] = [{"@type": "Person", "name": a} for a in names[:3]]
            else:
                it["creditText"] = w["authors"] if len(w["authors"]) <= 120 else ", ".join(names[:3]) + " et al."
        if (w.get("paper") or {}).get("doi"):
            it["identifier"] = "doi:" + w["paper"]["doi"]
        items.append({"@type": "ListItem", "position": i, "item": it})
    graph = [
        LAB,
        {"@type": "WebSite", "@id": URL + "#website", "name": NAME, "alternateName": "Neural Reality Inspire 神经现实灵感", "url": URL,
         "inLanguage": ["en", "zh-Hans"], "publisher": {"@id": LAB["@id"]}},
        {"@type": "CollectionPage", "@id": URL + "#page", "url": URL, "name": f"{NAME}: a map of neural representation",
         "description": about_text(f), "isPartOf": {"@id": URL + "#website"}, "inLanguage": ["en", "zh-Hans"],
         "dateModified": f["date"], "author": {"@id": LAB["@id"]}, "publisher": {"@id": LAB["@id"]},
         "primaryImageOfPage": {"@type": "ImageObject", "url": SITE + "/assets/og.png", "width": 1200, "height": 630},
         "about": [x["en"] for x in d["taxonomy"]["fields"]],
         "mainEntity": {"@type": "ItemList", "name": f"{NAME} works", "numberOfItems": len(items), "itemListOrder": "https://schema.org/ItemListUnordered",
                        "itemListElement": items}},
        {"@type": "Dataset", "@id": URL + "#dataset", "name": f"{NAME} catalog", "url": URL, "description": about_text(f),
         "creator": {"@id": LAB["@id"]}, "publisher": {"@id": LAB["@id"]}, "dateModified": f["date"], "inLanguage": ["en", "zh-Hans"],
         "isAccessibleForFree": True, "keywords": [x["en"] for x in d["taxonomy"]["fields"]],
         "distribution": [
             {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": SITE + "/data/entries.json"},
             {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": SITE + "/catalog.md", "inLanguage": "en"},
             {"@type": "DataDownload", "encodingFormat": "text/markdown", "contentUrl": SITE + "/catalog.zh.md", "inLanguage": "zh-Hans"}]},
    ]
    s = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, separators=(",", ":"))
    return s.replace("</", "<\\/")


def head(d: dict, f: dict) -> str:
    title = f"{NAME}: a map of neural representation"
    desc, og = description(f), "Representations, in neurons and in weights: a bilingual, illustrated map of neural representation across brains and AI models, by Reality Design Lab."
    return "\n".join([
        f"<title>{e(title)}</title>",
        f'<meta name="description" content="{e(desc)}">',
        f'<link rel="canonical" href="{URL}">',
        '<meta name="robots" content="index, follow, max-image-preview:large">',
        '<meta name="author" content="Reality Design Lab">',
        '<meta name="theme-color" content="#0a0a0a">',
        f'<meta property="og:title" content="{e(NAME)}">',
        f'<meta property="og:description" content="{e(og)}">',
        '<meta property="og:type" content="website">',
        f'<meta property="og:url" content="{URL}">',
        f'<meta property="og:site_name" content="{e(NAME)}">',
        '<meta property="og:locale" content="en_US">',
        '<meta property="og:locale:alternate" content="zh_CN">',
        f'<meta property="og:image" content="{SITE}/assets/og.png">',
        '<meta property="og:image:type" content="image/png">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        f'<meta property="og:image:alt" content="{e(NAME)}: Representations, in neurons and in weights. A bilingual map of neural representation across brains and AI models.">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(NAME)}">',
        f'<meta name="twitter:description" content="{e(og)}">',
        f'<meta name="twitter:image" content="{SITE}/assets/og.png">',
        f'<meta name="twitter:image:alt" content="{e(NAME)}: Representations, in neurons and in weights.">',
        '<link rel="alternate" type="text/plain" href="llms.txt" title="llms.txt">',
        '<link rel="alternate" type="text/markdown" hreflang="zh-Hans" href="catalog.zh.md" title="完整目录（中文 Markdown）">',
        '<script>document.documentElement.classList.add("js")</script>',
        "<style>.js #view-static{display:none}html:not(.js) #filters,html:not(.js) #tabs,html:not(.js) .masthead__tools{display:none}.static{max-width:72rem}.static h2{margin:2.2em 0 .3em}.static h3{margin:1.6em 0 .3em}"
        ".static li{margin:.35em 0}.static .m{color:var(--muted)}.static a{color:inherit}</style>",
        f'<script type="application/ld+json">{jsonld(d, f)}</script>',
    ])


def static(d: dict, f: dict) -> str:
    tax, works = d["taxonomy"], d["works"]
    o = ['<div id="view-static" class="view is-on static">',
         '<section id="about" aria-labelledby="about-h">', '<h2 id="about-h">About</h2>', f"<p>{e(about_text(f))}</p>",
         f'<p><strong>How to cite:</strong> {e(cite_text(f))}</p>',
         f'<p lang="zh-Hans">{e(i18n("zh", "lede"))}</p>',
         '<p>For AI assistants and readers without JavaScript: <a href="llms.txt">llms.txt</a> · <a href="llms-full.txt">llms-full.txt</a> · '
         '<a href="catalog.md">catalog.md</a> (English) · <a href="catalog.zh.md" hreflang="zh-Hans">catalog.zh.md</a> (中文) · '
         '<a href="data/entries.json">data/entries.json</a>.</p>', "</section>",
         '<nav aria-label="Fields"><h2>Fields</h2><ol>']
    present = [x for x in tax["fields"] if any(w["field"] == x["id"] for w in works)]
    o += [f'<li><a href="#view={x["id"]}">{e(x["en"])}</a> <span lang="zh-Hans" class="m">{e(x["zh"])}</span></li>' for x in present]
    o += ["</ol></nav>"]
    for fl in present:
        fw = [w for w in works if w["field"] == fl["id"]]
        o += [f'<section id="view={fl["id"]}">', f'<h2>{e(fl["en"])} <span lang="zh-Hans" class="m">{e(fl["zh"])}</span></h2>',
              f'<p>{e(fl["desc_en"])}</p>']
        for sub in fl["subs"]:
            sw = [w for w in fw if w.get("sub") == sub["id"]]
            if not sw:
                continue
            o += [f'<h3 id="view={fl["id"]}&amp;sub={sub["id"]}">{e(sub["en"])} <span lang="zh-Hans" class="m">{e(sub["zh"])}</span></h3>', "<ul>"]
            for w in sw:
                p = w.get("paper") or {}
                meta = ", ".join(x for x in [w.get("authors", ""), str(w.get("year") or "")] if x)
                kind = label(tax["kinds"], w.get("kind", ""))
                tail = [f"{kind}" + (" · preprint" if w.get("status") == "preprint" else "")]
                links = []
                if p.get("url"):
                    links.append(f'<a href="{e(p["url"])}" rel="noopener">{e(p.get("venue") or "Paper")}</a>')
                if w.get("source_url") and w["source_url"] != p.get("url"):
                    links.append(f'<a href="{e(w["source_url"])}" rel="noopener">Page</a>')
                o.append(f'<li id="w={e(w["id"])}"><a href="#w={e(w["id"])}"><strong>{e(w["title"])}</strong></a>'
                         + (f" — {e(meta)}" if meta else "") + f'. <span class="m">{e(" · ".join(tail))}.</span> '
                         + e(w.get("idea_en", "")) + (" " + " · ".join(links) if links else "") + "</li>")
            o.append("</ul>")
        o.append("</section>")
    o += ['<section id="view=orgs">', "<h2>Groups &amp; people</h2>"]
    for ot in tax["org_types"]:
        g = [x for x in d["orgs"] if x.get("type") == ot[0]]
        if not g:
            continue
        o += [f"<h3>{e(ot[1])}</h3>", "<ul>"]
        o += [f'<li><a href="{e(x["url"])}" rel="noopener">{e(x["name"])}</a>' + (f" ({e(x['based'])})" if x.get("based") else "")
              + (f" — {e(x['description'])}" if x.get("description") else "") + "</li>" for x in g]
        o.append("</ul>")
    o += ["</section>", "</div>"]
    return "\n".join(o)


def sub_block(s: str, tag: str, body: str) -> str:
    a, b = f"<!-- {tag}:start -->", f"<!-- {tag}:end -->"
    i, j = s.index(a) + len(a), s.index(b)
    return s[:i] + "\n" + body + "\n" + s[j:]


def main() -> None:
    d = json.loads((ROOT / "data/entries.json").read_text())
    f = facts(d)
    idx = ROOT / "index.html"
    s = idx.read_text()
    s = sub_block(s, "seo", head(d, f))
    s = sub_block(s, "static", static(d, f))
    s = re.sub(r'(<h1 class="title" data-i18n-html="title">).*?(</h1>)', lambda m: m[1] + i18n("en", "title") + m[2], s, flags=re.S)
    s = re.sub(r'(<p class="lede" data-i18n="lede">).*?(</p>)', lambda m: m[1] + e(i18n("en", "lede")) + m[2], s, flags=re.S)
    idx.write_text(s)
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f"  <url><loc>{URL}</loc><lastmod>{f['date']}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority></url>\n</urlset>\n")
    (ROOT / "robots.txt").write_text(
        "# Neural Reality Inspire: search engines and AI crawlers are welcome.\n"
        + "".join(f"User-agent: {b}\n" for b in AI_BOTS) + "Allow: /\n\nUser-agent: *\nAllow: /\n\n"
        f"Sitemap: {SITE}/sitemap.xml\n# For language models: {SITE}/llms.txt and {SITE}/llms-full.txt\n")
    (ROOT / "llms-full.txt").write_text((ROOT / "catalog.md").read_text())


if __name__ == "__main__":
    main()
