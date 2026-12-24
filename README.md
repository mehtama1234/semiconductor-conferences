# Semiconductor Conference Intelligence

Research project for ISCA, DAC, and ICCAD. Each conference has its own subfolder for source capture, normalized paper records, theme analysis, and deep explanatory pages. Shared taxonomy, provenance rules, and cross-conference synthesis live at the repository root.

The operating center is the [end-to-end research program](reports/end-to-end-research-program-v1.md): a first-principles, page-backed atlas of mechanisms, constraints, feedback loops, cross-conference relationships, and long-term research insights.

Start with the [research atlas index](reports/research-atlas-index-v1.md) for the complete reading and operating path.

The project studies themes, subthemes, and sub-subthemes in semiconductor and computer-system research, then asks what those patterns imply about the direction of the field. The collection policy is 2026-first: use 2026 paper data when publicly available, and use the latest complete accessible edition as a clearly labeled fallback when it is not. Initial labels are hypotheses until paper-level evidence is collected and adjudicated.

## What each folder holds

- `isca/` — International Symposium on Computer Architecture
- `dac/` — Design Automation Conference
- `iccad/` — International Conference on Computer-Aided Design
- `data/` — shared taxonomy and cross-conference normalized data
- `reports/` — cross-conference reports and synthesis
- `scripts/` — collection, normalization, classification, and audit tools

Do not treat conference-paper counts as market share, industrial adoption, or commercial success. Preserve source URLs, edition, identifiers, abstracts/metadata, dates, access status, evidence spans, confidence, and limits.

## Reader website (site/)

`python3 scripts/course_story/build.py all <kokoro-model-folder>` rebuilds the reader site in `site/`: a landing page that answers "what do these conferences say about where the field is going?", every theme, subtheme, deep read, direction and comparison article rendered from `reports/` in one house style, slides (present view, presenter view with notes, PDF, PowerPoint), a narrated video with captions, a share page, the `publish/` folder of web-served files, and an end-to-end browser test. Run `build.py pages` alone after regenerating any report.

## How the website start page is built

`site/index.html` is the conference's start page, built from the start-page kit: one page for each theme, a sources page
with every number, its source and where in it, and the kit's own CSS, one script and fonts in `site/sd-kit/`. It makes
no network request. The older pages stay in `site/`; the start page lists `earlier-index.html` and the pages its menu links to under "Earlier notes".

To rebuild it, with a checkout of the start-page kit beside this one (run `npm ci` there once):

```bash
scripts/build_site_from_kit.sh ../start-page-kit
```

Open `site/index.html` in a browser; the folder also works from any static host. `site/site.json` records the kit
commit and the export date.
