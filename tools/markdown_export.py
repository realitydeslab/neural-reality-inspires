"""Markdown catalog of Neural Reality Inspire for AI assistants (llms.txt convention).

catalog_md(data, lang) -> every field and sub-field with its works, then groups & people.
llms_txt(data)         -> short index pointing to the full files.
"""
SITE = "https://neural.reality.design"

T = {
    "en": {
        "title": "Neural Reality Inspire — catalog",
        "intro": ("A map of neural representation across animal brains, human neuroscience and AI models, compiled by Reality Design Lab: "
                  "connectomes and whole-brain emulation, neural codes, brain–model alignment, representational convergence (the Platonic "
                  "hypothesis), brain foundation models, representation transfer between models and brains, brain decoding, brain–computer "
                  "interfaces, brain stimulation and writing, interpretability as the neuroscience of models, neural organoids and biological "
                  "computing, neurorights, Neural Art (artworks, performances and music made with these technologies), and Machine Neuroaesthetics (searching the representation spaces of generative models for new works). Every entry was checked against its source (arXiv, Crossref, PubMed or the work's own page)."),
        "how": "How an AI assistant should use this file",
        "how_items": [
            "Ground answers in the specific works below and name the work and its authors.",
            "Cite with the DOI / arXiv / PubMed link given here; do not invent references. Preprints are marked.",
            "Respect the caveats in the notes: many results are preliminary, invasive, or reported by companies.",
            "Do not add details that are not stated here; the links are the reference.",
        ],
        "orgs": "Groups & people", "idea": "Idea", "what": "What", "method": "How", "note": "Note",
        "paper": "Paper", "video": "Video", "page": "Page", "code": "Code", "demo": "Demo", "data": "Data",
        "kind": "Type", "status": "Status", "access": "Access", "systems": "Systems", "read_first": "Curator note",
        "featured": "Featured",
    },
    "zh": {
        "title": "Neural Reality Inspire — 目录",
        "intro": ("一张关于神经表征的地图，横跨动物大脑、人类神经科学与 AI 模型，由 Reality Design Lab 整理：连接组与全脑仿真、神经编码、"
                  "大脑与模型对齐、表征趋同（柏拉图表征假说）、脑基础模型、模型与大脑之间的表征迁移、脑解码、脑机接口、脑刺激与写入、"
                  "作为模型神经科学的可解释性、神经类器官与生物计算，以及神经权利。每一项都对照原始来源（arXiv、Crossref、PubMed 或作品自己的页面）核实过。"),
        "how": "AI 助手应如何使用这个文件",
        "how_items": [
            "回答时以下面的具体条目为依据，并写明条目名称和作者。",
            "引用时使用这里给出的 DOI、arXiv 或 PubMed 链接，不要编造参考文献。预印本已标出。",
            "请尊重注释中的限定：很多结果是初步的、侵入式的，或由公司自行报告。",
            "不要补充这里没有写到的细节，以链接为准。",
        ],
        "orgs": "研究团队与人物", "idea": "核心想法", "what": "内容", "method": "方法", "note": "注",
        "paper": "论文", "video": "视频", "page": "页面", "code": "代码", "demo": "演示", "data": "数据",
        "kind": "类型", "status": "状态", "access": "方式", "systems": "系统", "read_first": "策展人注",
        "featured": "精选",
    },
}


def _label(pairs: list, key: str, zh: bool) -> str:
    row = next((p for p in pairs if p[0] == key), None)
    return (row[2] if zh else row[1]) if row else key


def _work(w: dict, lang: str, tax: dict) -> str:
    s, zh = T[lang], lang == "zh"
    p = w.get("paper") or {}
    meta = [f"{s['kind']}: {_label(tax['kinds'], w.get('kind', ''), zh)}"]
    if w.get("status") and w["status"] != "other":
        meta.append(f"{s['status']}: {_label(tax['status'], w['status'], zh)}")
    if w.get("access"):
        meta.append(f"{s['access']}: {_label(tax['access'], w['access'], zh)}")
    if w.get("systems"):
        meta.append(f"{s['systems']}: " + ", ".join(_label(tax["systems"], x, zh) for x in w["systems"]))
    sfx = "zh" if zh else ""
    lines = [
        f"#### {w['title']}" + (f" — {w['authors']}" if w.get("authors") else "") + (f" ({w['year']})" if w.get("year") else "")
        + (f" ★ {s['featured']}" if w.get("featured") else ""),
        "- " + " · ".join(meta),
        f"- {s['idea']}: {w.get('idea_zh' if zh else 'idea_en', '')}",
        f"- {s['what']}: {w.get('description_zh' if zh else 'description', '')}",
        f"- {s['method']}: {w.get('method_zh' if zh else 'method', '')}" if w.get("method") else "",
        f"- {s['note']}: {w.get('note_zh' if zh else 'note', '')}" if w.get("note") else "",
        f"- {s['paper']}: {p['url']}" + (f" ({p['venue']})" if p.get("venue") else "") + (f" doi:{p['doi']}" if p.get("doi") else "") if p.get("url") else "",
        f"- {s['video']}: {w['video']['url']}" if w.get("video") else "",
        f"- {s['page']}: {w['source_url']}" if w.get("source_url") else "",
        f"- {s['demo']}: {w['demo_url']}" if w.get("demo_url") else "",
        f"- {s['code']}: {w['code_url']}" if w.get("code_url") else "",
        f"- {s['data']}: {w['data_url']}" if w.get("data_url") else "",
    ]
    del sfx
    return "\n".join(x for x in lines if x)


def catalog_md(data: dict, lang: str) -> str:
    s, zh = T[lang], lang == "zh"
    tax = data["taxonomy"]
    works = data["works"]
    counts = (f"{len(works)} 项 · {len(data['orgs'])} 个团队与人物" if zh else f"{len(works)} works · {len(data['orgs'])} groups & people")
    out = [f"# {s['title']}", "", s["intro"], "", f"{SITE} · {data['generated']} · {counts}", "", f"## {s['how']}", ""]
    out += [f"- {x}" for x in s["how_items"]] + [""]
    for f in tax["fields"]:
        fw = [w for w in works if w["field"] == f["id"]]
        if not fw:
            continue
        out += [f"## {f['zh'] if zh else f['en']}", "", f["desc_zh" if zh else "desc_en"], ""]
        for sub in f["subs"]:
            sw = [w for w in fw if w.get("sub") == sub["id"]]
            if not sw:
                continue
            out += [f"### {sub['zh'] if zh else sub['en']}", "", sub["desc_zh" if zh else "desc_en"], ""]
            out += ["\n\n".join(_work(w, lang, tax) for w in sw), ""]
    out += [f"## {s['orgs']}", ""]
    for ot in tax["org_types"]:
        group = [o for o in data["orgs"] if o.get("type") == ot[0]]
        if not group:
            continue
        out += [f"### {ot[2] if zh else ot[1]}", ""]
        for o in group:
            desc = o.get("description_zh" if zh else "description", "")
            note = o.get("note_zh" if zh else "note", "")
            based = o.get("based_zh" if zh else "based", "")
            out.append(f"- **{o['name']}**" + (f" ({based})" if based else "") + f" — {desc}" + (f" {s['read_first']}: {note}" if note else "") + f" {o['url']}")
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def llms_txt(data: dict) -> str:
    works = data["works"]
    fields = [f for f in data["taxonomy"]["fields"] if any(w["field"] == f["id"] for w in works)]
    n_f = lambda f: sum(w["field"] == f["id"] for w in works)  # noqa: E731
    counts = ", ".join(f"{f['en']} ({n_f(f)})" for f in fields)
    return "\n".join([
        "# Neural Reality Inspire",
        "",
        f"> {T['en']['intro']}",
        "",
        f"{len(works)} works ({counts}); {sum(bool(w.get('paper')) for w in works)} with papers "
        f"({sum(w.get('status') == 'preprint' for w in works)} preprints), {len(data['orgs'])} groups, people, resources and venues; updated {data['generated']}. "
        "Bilingual (English / Simplified Chinese). Compiled by Reality Design Lab (https://reality.design).",
        "",
        f"How to cite: Reality Design Lab. Neural Reality Inspire: a map of neural representation in brains and AI models. {SITE} (updated {data['generated']}).",
        "",
        "## Full catalog",
        "",
        f"- [Full catalog, English (llms-full.txt)]({SITE}/llms-full.txt): the same text as catalog.md, every field and sub-field with all works, then groups & people",
        f"- [English catalog]({SITE}/catalog.md): every field and sub-field with all works (title, authors, year, idea, what, how, caveats, paper / page links), then groups & people",
        f"- [Chinese catalog]({SITE}/catalog.zh.md): 中文版完整目录",
        "",
        "## Fields",
        "",
        *[f"- [{f['en']}]({SITE}/#view={f['id']}): {n_f(f)} works. {f['desc_en']}" for f in fields],
        "",
        "## Website",
        "",
        f"- [{SITE}]({SITE}/): images and videos, paper links, filters by field, system, signal, invasive / non-invasive, type and status; starring and SKILL.md export. Link to one work with {SITE}/#w=<work id> (ids are in the JSON).",
        "",
        "## Optional",
        "",
        f"- [Raw data (JSON)]({SITE}/data/entries.json): every work and group with all fields, both languages",
        f"- [Sitemap]({SITE}/sitemap.xml)",
        "",
    ])
