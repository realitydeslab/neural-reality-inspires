---
description: Research one or more papers, models, datasets, demos, devices, labs or people for Neural Reality Inspire, add them (bilingual, classified, verified, with an allowed image or video), rebuild the site and catalogs, and publish.
argument-hint: <arXiv id / DOI / PubMed id / project URL / lab or person> [, another …] [--no-push]
---

# Add to Neural Reality Inspire

Input: `$ARGUMENTS` — one or more works (arXiv / DOI / PMID / URL), labs or people, comma-separated. `--no-push` = build and preview locally, do not commit or publish.

Read `data/RESEARCH_BRIEF.md`, `data/SCHEMA.md` and `data/taxonomy.json` first. The map has thirteen research fields in four groups plus the group Art and machine aesthetics: Machine Neuroaesthetics (using models' neural representations to find new works) and the Neural Art column (artworks, performances and music made with these technologies; kinds artwork / performance / music / film, org type artist):
Connectomes & Whole-Brain Emulation, Neural Codes in Brains (biological brains); Brain–Model Alignment, Representational Convergence,
Brain Foundation Models, Representation Transfer (where brains and models meet); Brain Decoding, Brain–Computer Interfaces,
Brain Stimulation & Writing (reading and writing brains); Interpretability as Model Neuroscience, Neural Organoids & Biological
Computing, Neurorights & Society (machines and living tissue as brains).

## Steps

1. **Log Amber's words first.** If the request carries Amber's words, append them verbatim (dated, with source) to `plan/research-log.md` (internal notes, not published) before anything else.
2. **Check duplicates.** `grep -il "<title words or arXiv id>" data/raw/*.json data/orgs/*.json`.
3. **Research and verify** each work: `python3 tools/check_media.py --arxiv <id> | --doi <doi> | --pmid <pmid> | --page <url>`. Title, authors, venue, year and every number must come from the source; mark `status` peer-reviewed or preprint.
4. **Find a visual** (see the image rules in `data/SCHEMA.md`): project page `--og <url>`, an authors' video, open-licence figures `--figs <arXiv id | PMCid>` (only if `is_cc`), an institutional press image, or `tools/screenshot.sh <demo url> <name>`. Record `kind`, `credit`, `licence` and `source` for every image.
5. **Write** `data/raw/add-<slug>.json` (works, leads, dropped) or `data/orgs/add-<slug>.json` (groups and people), English and Chinese.
6. **Validate.** `python3 tools/validate.py data/raw/add-<slug>.json` until ✓.
7. **Build.** `python3 tools/build_data.py` (downloads and compresses images into `assets/img/`). Check `data/dropped.json` for dead media and title mismatches. Add today's record at the top of `data/updates.json` (date, en, zh, note_en, note_zh).
8. **Preview** (optional): `./serve.sh`, open `http://localhost:8939/#view=works&q=<title>`.
9. **Publish** (skip with `--no-push`): `tools/publish.sh "feat(data): add <name> (<n> works)"`
   It validates every batch, rebuilds, refuses to publish if validation fails or works disappeared, then commits and pushes.
10. **Report**: what was added (per field), visuals found, what was dropped and why, live URL.
