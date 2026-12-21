# Neural Reality Inspire

**https://neural.reality.design**

Representations, in neurons and in weights. A bilingual (English / 中文), illustrated map of **neural representation** across animal brains, human neuroscience and AI models: how brains and machines represent the world, and whether one can read, write or translate the other. Every entry was checked against its source (arXiv, Crossref, PubMed or the work's own page), is marked peer-reviewed or preprint, invasive or non-invasive, and is shown with an open-licence figure, a project or lab image, or a playable video. Built by [Reality Design Lab](https://reality.design). Sibling of [Augmented](https://augmented.reality.design), [Generative](https://generative.reality.design), [Somatic](https://somatic.reality.design), [Protocolized](https://protocolized.reality.design), [Machinic](https://machinic.reality.design) and [More-than-Human](https://more-than-human.reality.design) Reality Inspire.

## What's inside

- **Atlas**: the featured paper (*The Platonic Brain*, arXiv 2611.05097), a short reading path, thirteen research fields in four groups, then Neural Art and Machine Neuroaesthetics:
  - Biological brains: **Connectomes & Whole-Brain Emulation** (fly connectome and models, mouse and human connectomics, worms and fish, embodied simulation, emulation roadmaps, atlases) · **Neural Codes in Brains** (space, vision, population dynamics, language, memory, recording at scale).
  - Where brains and models meet: **Brain–Model Alignment** (vision, language and audio models vs cortex, brain-tuned models, datasets and benchmarks, caveats) · **Representational Convergence** (the Platonic hypothesis, convergence in brains and brain models, universal dimensions, across species, metrics) · **Brain Foundation Models** (EEG/MEG, fMRI, spiking populations, universal multimodal models, digital twins) · **Representation Transfer** (stitching, latent and cache communication, large to small, shared features, between brains and species).
  - Reading and writing brains: **Brain Decoding** (images and video, imagery and dreams, language, music, emotion and pain, memory and space, attention and consciousness, body and social) · **Brain–Computer Interfaces** (movement, speech and handwriting, brain–spine, non-invasive, devices and trials) · **Brain Stimulation & Writing** (visual and auditory prostheses, touch, adaptive DBS, decoded neurofeedback, memory and dreams, TMS and ultrasound, optogenetic writing).
  - Machines and living tissue as brains: **Interpretability as Model Neuroscience** (features, circuits, probing, steering, internal states, neuroscience ↔ interpretability) · **Neural Organoids & Biological Computing** (organoid intelligence, learning in a dish, reservoir computing, models of living networks, grafts, wetware platforms, ethics) · **Neurorights & Society**.
  - Art and machine aesthetics: **Machine Neuroaesthetics** (discovering concepts in generative models, steering generation through features, exploring latent spaces for new works, open-ended search for the new, brain-guided generation, machine taste and aesthetic judgement) · **Neural Art** (brainwave music and sound, brain-data visuals and installations, decoded minds and dream images, performance and shared brains, living neurons as artists, neural networks as brains, connectomes and neuroimaging as art, art by BCI users).
- **Highlights**: a curated tab (also a strip on the Atlas) of works that are fun, discoveries that change the picture, and the newest things worth knowing, each with one line on why. Edit `data/highlights.json`.
- **What's New**: what the latest update added.
- **Groups & People**: researchers, labs, companies, consortia, datasets and the venues where the work is published, each with a curator note on why to follow them and what to read first; Amber's list of groups is marked.
- **All works** with search and filters (field, invasive / non-invasive / in vitro / in silico, system, signal, type, peer-reviewed / preprint, list, era), **Papers**, **Starred** (export as `SKILL.md`, `README.md` or a reading list).

## For AI assistants

- [`llms.txt`](llms.txt): index
- [`catalog.md`](catalog.md) / [`catalog.zh.md`](catalog.zh.md): full catalog in English / Chinese
- [`llms-full.txt`](llms-full.txt): the English catalog as one plain-text file
- [`data/entries.json`](data/entries.json): raw data

The page itself also works without JavaScript: `tools/prerender.py` writes every field, sub-field, work and group into `index.html` as static HTML (hidden once the app starts), plus the search metadata (canonical, Open Graph and Twitter card with `assets/og.png`, JSON-LD WebSite / CollectionPage with an ItemList of all works / Dataset), `sitemap.xml`, `robots.txt` (search and AI crawlers allowed) and `llms-full.txt`. `build_data.py` runs it on every build; to regenerate from the current data alone run `python3 tools/prerender.py`. Each work can be linked as `https://neural.reality.design/#w=<id>` and each field as `#view=<field id>`; both work with and without JavaScript. The share image's source is `assets/og.svg`.

## Maintain it with AI

Open this folder in [Claude Code](https://claude.com/claude-code) and run:

```text
/add-work https://arxiv.org/abs/2611.05097
/add-work Kamitani lab, Brain-JEPA
```

`/add-work` (in [`.claude/commands/`](.claude/commands/)) verifies the work against its source, finds an allowed image or video, writes it in both languages, rebuilds and publishes. Rules: [`data/RESEARCH_BRIEF.md`](data/RESEARCH_BRIEF.md) (inclusion, verification, images) and [`data/SCHEMA.md`](data/SCHEMA.md) (data format and image licence rules).

| Script | Purpose |
|---|---|
| `python3 tools/check_media.py --arxiv <id>` / `--doi` / `--pmid` / `--page <url>` | Verify a paper or page: title, authors, venue, year, licence |
| `python3 tools/check_media.py --og <page>` / `--figs <arXiv id or PMCid>` / `<image or video url>` | Find and check images: project-page images, open-licence figures (with licence), videos |
| `tools/screenshot.sh <url> <name>` | Screenshot a public demo page |
| `python3 tools/validate.py data/raw/<file>.json` (or `--all`) | Check a batch: bilingual fields, taxonomy ids, image credits and licences, duplicates |
| `python3 tools/build_data.py [--recheck]` | Merge batches, verify ids and videos, download and compress images to `assets/img/` (WebP, ≤ 800 px), write `data/entries.*`, catalogs and `llms.txt` |
| `python3 tools/prerender.py` | Rewrite the static catalogue and SEO metadata in `index.html`, `sitemap.xml`, `robots.txt`, `llms-full.txt` from `data/entries.json` (run by `build_data.py`) |
| `python3 tools/indexnow.py` | Optional, after publishing: send the live sitemap's URLs to IndexNow (Bing, Yandex, Seznam, Naver); key file `3270cca7e9ed6df965bbdca2cbdec689.txt` at the root |
| `python3 tools/mktax.py` | Regenerate `data/taxonomy.json` (fields, sub-fields, vocabularies) |
| `tools/publish.sh "<message>"` | Validate all, rebuild, refuse on errors or unexpected removals, commit and push |

## Run locally

```bash
./serve.sh   # rebuilds data/ and serves http://localhost:8939
```

## Data layout

| Path | Contents |
|---|---|
| `data/taxonomy.json` | Fields and sub-fields, groups, systems, signals, access, types, status, group types, lists |
| `data/raw/*.json` | Research batches: works, leads, dropped |
| `data/orgs/*.json` | Groups & People records |
| `data/updates.json` | What's New notes |
| `data/highlights.json` | Highlights: work ids with a theme (fun / discovery / new) and a one-line why in both languages |
| `data/entries.json`, `data/entries.js`, `data/details.json` | Built dataset used by the site |
| `data/media_cache.json`, `data/dropped.json`, `data/leads.json` | Verification cache; dropped works and dead media; leads not yet added |
| `assets/img/` | Compressed local copies of every image and video poster |

## Credits

Every image is credited on its work with its source and licence: figures only from openly licensed papers (CC BY and similar), otherwise images from the work's own project, lab or institution page, or video posters. They remain their owners'. To suggest a correction or an addition, please open an issue.
