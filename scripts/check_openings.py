#!/usr/bin/env python3
"""Check the opening band of each page, which scripts/check_plain_words.py does not read (it starts at <main>).

Uses the same rules as that checker: every distinct number in the opening (title, answer, opening line and the
number cards) must be the same as at the git ref, and no sentence may be over 26 words. A house label added to a
card ("· Measured") is not a number and does not count.

    python3 scripts/check_openings.py site/earlier-index.html site/themes.html
    python3 scripts/check_openings.py --all     # the landing page, the course map and the section index pages

Exit 1 if any opening has a changed fact or a long sentence.
"""
from __future__ import annotations

import argparse
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "scripts")]
import check_plain_words as P  # noqa: E402

PAGES = ["site/earlier-index.html", "site/course-map.html"] + [f"site/{s}.html" for s in
         ("themes", "subthemes", "deep-reads", "directions", "comparisons", "guide", "notes")]

LABELS = re.compile(r"\s*·\s*(Measured|Simulated|Planning estimate|Assumed|Not known|Illustrative)\b")


def opening(page_html: str) -> str:
    """The opening band's reading text, one block per line: title, answer, opening line, then each card."""
    m = re.search(r'<header class="rs-hero">(.*?)</header>', page_html, re.S)
    if not m:
        return ""
    band = re.sub(r'<div class="rs-top">.*?</div>', " ", m.group(1), count=1, flags=re.S)   # the brand bar
    band = re.sub(r"<(script|style|svg)\b.*?</\1>", " ", band, flags=re.S)
    blocks = []
    for b in re.finditer(r"<(h1|p|li)\b[^>]*>(.*?)</\1>", band, re.S):
        inner = b.group(2)
        if b.group(1) == "li":   # a card: its number, then its label and note as one line
            inner = re.sub(r'<p class="k">\d+ · ', '<p class="k">', inner)
        text = html.unescape(re.sub(r"<[^>]+>", " ", inner))
        text = LABELS.sub("", re.sub(r"\s+", " ", text)).strip()
        if text:
            blocks.append(text)
    return "\n".join(blocks)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("pages", nargs="*")
    ap.add_argument("--ref", default="origin/main")
    ap.add_argument("--all", action="store_true", help="the landing page, the course map and the section index pages")
    a = ap.parse_args()
    pages = list(a.pages) + (PAGES if a.all else [])
    bad = changed_all = long_all = 0
    for path in pages:
        new, old = opening((ROOT / path).read_text(encoding="utf-8")), opening(P.at_ref(path, a.ref))
        before, after = P.facts(old), P.facts(new)
        added = sorted(n for n in after if n not in before)
        dropped = sorted(n for n in before if n not in after)
        longs = [s for s in P.sentences(new) if len(s.split()) > P.MAX_WORDS]
        changed_all += len(added) + len(dropped)
        long_all += len(longs)
        ok = not added and not dropped and not longs
        bad += not ok
        print(f"{path}: {'ok' if ok else 'CHECK'} · {len(after)} distinct numbers, {len(added) + len(dropped)} changed · {len(longs)} long")
        for n in added:
            print(f"    added   {n}")
        for n in dropped:
            print(f"    dropped {n}")
        for s in longs:
            print(f"    long ({len(s.split())} words): {s[:160]}")
    print(f"{len(pages)} openings · {changed_all} changed facts · {long_all} long sentences")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
