# Research brief: Neural Reality Inspire

**Site:** https://neural.reality.design (Reality Design Lab, sibling of augmented / generative / somatic / protocolized / machinic / more-than-human .reality.design).

**What it is:** a richly illustrated, bilingual (EN / 中文) map of **neural representation** across animal brains, human neuroscience and AI models (LLMs and others), organised by field and sub-field (`data/taxonomy.json`). Each entry is a verified work with an image or a playable video. Readers are designers, HCI and AI researchers who want to know what exists, what it actually showed, and where to look next.

## Inclusion

Include the works that a well-read researcher in the sub-field would name: the founding papers, the current state of the art (2024–Dec 2026 is especially important), key datasets, models, demos and devices, and the strongest critiques. Prefer works with something to show (a project page, a demo, a video, an open-licence figure). Do not pad: 4–8 strong entries per sub-field is the target; more where the sub-field is busy.

## Verification (every entry, no exceptions)

1. Resolve the identifier with `python3 tools/check_media.py`:
   - arXiv: `--arxiv <id>` (title, authors, date, licence). Keep `status: "preprint"` unless a peer-reviewed version exists (then cite that, with DOI, and keep the arXiv id too).
   - DOI: `--doi <doi>` (Crossref title, authors, venue, year, type; `posted-content` = preprint, e.g. bioRxiv).
   - PubMed: `--pmid <pmid>` (title, journal, year, DOI, PMCID).
   - Web pages (demos, companies, labs, laws, datasets): `--page <url>` (must load, title must match). Some publishers return 403 to scripts: then verify via DOI/PubMed instead and use the DOI URL.
2. The title in `paper.title` and the entry `title` must be the source's own title. Authors, venue, year and every number in the description must come from the source (abstract or page you actually read), never from memory. If you cannot confirm a detail, leave it out.
3. Record how you checked in `verified` (e.g. `"crossref 2026-12-17"`).
4. Anything you cannot verify (broken link, wrong paper, cannot find the source) goes in `dropped` with the reason. Never invent a title, author, venue, number, URL or image.
5. Today is 2026-12-17. Many relevant works are from 2025–2026 and may be newer than your training data: search for them (web search, arXiv listing, lab pages) and verify; do not assume.

## Images and videos (the site must not look poor)

Aim for an allowed image or a video on **every** entry. In order:
1. The work's own project page: `--og <project page>` lists og:image, large images, embedded YouTube and mp4. Project pages (github.io etc.) are the best source.
2. A video by the authors / lab / company / conference (YouTube, Vimeo): talk, demo, explainer. Verify with `python3 tools/check_media.py <video url>` (must be `ok`).
3. Open-licence paper figures: `--figs <arXiv id>` or `--figs PMC1234567`. Use only when `is_cc` is true. Pick the most telling figure (often the overview figure, Fig. 1), not a table of numbers. Credit: "Surname et al. YEAR, venue/arXiv id, Fig. N", licence exactly.
4. The institution's press release image about this work (`kind: press`).
5. A screenshot of the work's own public demo page: `tools/screenshot.sh <url> <name>`, then `"url": "local:data/shots/<name>.png"`, `kind: screenshot`. Look at the PNG (Read tool) before using it: no cookie banners, no blank pages.
Check every image URL with `python3 tools/check_media.py <image url>` (must be `ok`). Never use a figure from a non-open paper or a journal og:image for one. See `data/SCHEMA.md` → Image rules.

## Writing

- `description`: 2–3 sentences, concrete: what system, what data (how many people / animals / hours), what was found, with the source's numbers. No hype words (groundbreaking, revolutionary). Say "reported" for company claims.
- `idea_en`: one line a designer would remember.
- `note`: optional caveat (e.g. "company-reported, not peer-reviewed", "decodes gist, not words", "invasive, 1 participant").
- Chinese (`*_zh`): natural Chinese for a Chinese researcher; keep proper nouns in the original.
- Invasive vs non-invasive (`access`) matters to Amber: set it on every decoding / BCI / stimulation entry.

## Sources to mine first

- Amber's messages and links: `plan/research-log.md` (every link she gave must appear unless broken or wrong; list any you drop). Put `"collections": ["amber"]` on these.
- The Digital Neural Transfer project (read-only, never write there): `/home/amber/orca/projects/DigitalNeuralTransfer/research/*.md`, `research/literature-map.md`, `kb/*.bib`, `kb/sources/*.md`. Put `"collections": ["dnt"]` and `"dnt": "<citekey>"` on these.
- Neural Representational Interaction (read-only): `/home/amber/orca/projects/NeuralRepresentationalInteraction/research/*.md`, `kb/`.
- The previous build's 90 entries (a candidate pool only; re-verify everything): `plan/old-v1-entries.json`.
- Your own search for the important works, labs, datasets, models, demos and talks.

## Output

One file per batch: `data/raw/<batch>.json` (see `data/SCHEMA.md`). Validate with `python3 tools/validate.py data/raw/<batch>.json` until it passes. Do not edit other batches, the taxonomy, the site code, or anything outside this repo.
