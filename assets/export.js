/* Neural Reality Inspire — Markdown export (SKILL.md / README.md / reading list). */
(() => {
  "use strict";
  const SITE = "https://neural.reality.design";

  const text = {
    work(w, lang) {
      const zh = lang === "zh";
      return { description: zh ? w.description_zh : w.description, idea: zh ? w.idea_zh : w.idea_en, method: zh ? w.method_zh : w.method, note: zh ? w.note_zh : w.note };
    },
  };

  const L = {
    en: {
      skillDesc: (n) => `${n} works I starred in Neural Reality Inspire (${SITE}): neural representation in brains and AI models — decoding, BCIs, brain foundation models, representational convergence, interpretability, organoids. For each: what it is, its core idea, how it works, caveats, and paper / video links. Use when brainstorming projects on brains and AI, writing related work, or planning a course.`,
      skillTitle: "Neural representation: my starred works",
      source: (d, n) => `Source: ${SITE} · exported ${d} · ${n} works.`,
      howTitle: "How to use this skill",
      how: [
        "Start from these works and name the work and creator you build on.",
        "Propose new directions by combining systems, signals and methods from two or more works.",
        "Cite papers only with the DOI / URL listed here; do not invent references.",
        "Do not invent details that are not described here.",
      ],
      field: "Field", organisms: "Systems", idea: "Idea", what: "What it is", method: "How it works", note: "Note",
      paper: "Paper", video: "Video", page: "Project page",
      readmeTitle: "My picks from Neural Reality Inspire",
      readmeIntro: (n) => `${n} works I starred on ${SITE}. For an AI assistant, load the companion SKILL.md.`,
      listTitle: "Reading list — Neural Reality Inspire",
    },
    zh: {
      skillDesc: (n) => `我在 Neural Reality Inspire（${SITE}）收藏的 ${n} 项，涵盖大脑与 AI 模型中的神经表征：脑解码、脑机接口、脑基础模型、表征趋同、可解释性与类器官。每项包括：内容、核心想法、方法、注意事项，以及论文和视频链接。在构思大脑与 AI 相关的项目、撰写相关研究综述或准备课程时使用。`,
      skillTitle: "神经表征：我的收藏",
      source: (d, n) => `来源：${SITE} · 导出于 ${d} · 共 ${n} 件作品。`,
      howTitle: "如何使用这个 skill",
      how: [
        "从这些作品出发，并说明借鉴的是哪件作品、哪位创作者。",
        "把两项或更多条目的系统、信号与方法组合起来，提出新的方向。",
        "引用论文时只使用这里列出的 DOI 或链接，不要编造参考文献。",
        "不要编造这里没有描述的细节。",
      ],
      field: "领域", organisms: "系统", idea: "核心想法", what: "内容", method: "方法", note: "注",
      paper: "论文", video: "视频", page: "项目主页",
      readmeTitle: "我在 Neural Reality Inspire 的收藏",
      readmeIntro: (n) => `我在 ${SITE} 收藏的 ${n} 件作品。给 AI 助手使用时，请加载配套的 SKILL.md。`,
      listTitle: "阅读清单 — Neural Reality Inspire",
    },
  };

  const label = (pairs, k, zh) => { const r = pairs.find((p) => p[0] === k); return r ? (zh ? r[2] : r[1]) : k; };
  const fieldName = (data, id, zh) => { const f = data.taxonomy.fields.find((x) => x.id === id); return f ? (zh ? f.zh : f.en) : id; };
  const subName = (data, w, zh) => {
    const f = data.taxonomy.fields.find((x) => x.id === w.field);
    const s = f && f.subs.find((x) => x.id === w.sub);
    return s ? (zh ? s.zh : s.en) : "";
  };
  const names = (w) => w.authors || "";

  function block(w, data, lang) {
    const s = L[lang], zh = lang === "zh", t = text.work(w, lang);
    const p = w.paper || {};
    return [
      `### ${w.title} — ${names(w, data)}${w.year ? ` (${w.year})` : ""}`,
      `- ${s.field}: ${fieldName(data, w.field, zh)} / ${subName(data, w, zh)}`,
      `- ${s.organisms}: ${(w.systems || []).map((o) => label(data.taxonomy.systems, o, zh)).join(", ")}`,
      t.idea ? `- ${s.idea}: ${t.idea}` : "",
      t.description ? `- ${s.what}: ${t.description}` : "",
      t.method ? `- ${s.method}: ${t.method}` : "",
      t.note ? `- ${s.note}: ${t.note}` : "",
      p.url ? `- ${s.paper}: ${p.url}${p.venue ? ` (${p.venue})` : ""}` : "",
      w.video && w.video.url ? `- ${s.video}: ${w.video.url}` : "",
      w.source_url ? `- ${s.page}: ${w.source_url}` : "",
    ].filter(Boolean).join("\n");
  }
  const today = () => new Date().toISOString().slice(0, 10);

  function skillMd(list, data, lang) {
    const s = L[lang];
    return [
      "---", "name: neural-representation-inspiration", `description: ${s.skillDesc(list.length)}`, "---", "",
      `# ${s.skillTitle}`, "", s.source(today(), list.length), "", `## ${s.howTitle}`, "",
      ...s.how.map((x) => `- ${x}`), "", ...list.map((w) => block(w, data, lang) + "\n"),
    ].join("\n");
  }
  function readmeMd(list, data, lang) {
    const s = L[lang];
    return [`# ${s.readmeTitle}`, "", s.readmeIntro(list.length), "", ...list.map((w) => block(w, data, lang) + "\n")].join("\n");
  }
  function readingList(list, data, lang) {
    const s = L[lang];
    const rows = list.filter((w) => w.paper && w.paper.url).sort((a, b) => (a.year || 0) - (b.year || 0))
      .map((w) => `- ${names(w, data)} (${w.year || "n.d."}). *${w.title}*.${w.paper.venue ? ` ${w.paper.venue}.` : ""} ${w.paper.doi ? `https://doi.org/${w.paper.doi}` : w.paper.url}`);
    return [`# ${s.listTitle}`, "", s.source(today(), rows.length), "", ...rows, ""].join("\n");
  }

  window.NriText = text;
  window.NriExport = { skillMd, readmeMd, readingList };
})();
