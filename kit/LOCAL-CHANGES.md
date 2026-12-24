# Changes made to the vendored kit in this repo

The kit came from the house kit library at 54d3ec9 (main). These are the only changes made here. Each could go back into the kit.

1. `render_lecture.py`, `block_html`: block type `{"type": "html", "html": ...}` passes markup through unchanged. The course generator uses it for blocks it has already laid out with kit classes.
2. `render_lecture.py`, `panel_html`: a panel may carry `{"html": ...}` as its body. The course generator uses it for a set of drawings with their notes.
3. `fonts/latinmodern-math-subset.woff2` and its licence: a 42 KB subset of Latin Modern Math. `scripts/course_story/board/site.css` lists it last in each font stack. It draws symbols the text fonts lack, such as ∂, ≈ and arrows.

Earlier copies of this kit added the chips `our drawing`, `from the papers`, `from the catalog` and `counted`. Those chips are gone. The site now uses only the house evidence labels: Measured, Simulated, Planning estimate, Assumed, Not known and Illustrative. `scripts/course_story/visuals.py` maps each drawing and chart to one of them.

Not a kit change, but part of the same update: `scripts/course_story/board/site.css` (copied to `site/kit/site.css`) lets a plain code block from a Markdown note scroll inside its own box, so no page scrolls sideways at 390 px.

## Trimmed kit (this repository is public)

This repository carries a trimmed copy of the kit. Left out: `scenes/` (the harvested board drawings carry text from other projects), `gallery.html`, `tools/`, `tests/` and `demo/`. `scenes.py` stays, but `scenes.board()` has no drawings to read here. Nothing in this repository calls it. `tokens.json` names its source as "the house design boards" instead of the projects it came from. The kit README still lists the files that are left out; it describes the whole kit.
