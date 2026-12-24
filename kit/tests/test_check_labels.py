import sys
import tempfile
import unittest
from pathlib import Path

KIT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(KIT))
import check_labels as L  # noqa: E402
import render_lecture as R  # noqa: E402

ILL = R.chip("Illustrative")


def panel(body, chip=ILL, head="A drawing", cap="Drawn for lecture 3 of 2024."):
    return (f'<figure class="rs-media"><div class="rs-mh"><span>{head}</span>{chip}</div>'
            f'<div class="rs-mb">{body}</div><figcaption class="ck-cap">{cap}</figcaption></figure>')


class Numbers(unittest.TestCase):
    def test_svg_text_with_numbers_is_a_problem(self):
        page = panel('<svg viewBox="0 0 10 10"><text x="1" y="2">0.40</text></svg>', head="Attention shares")
        self.assertEqual(L.problems_in(page), ["Attention shares"])

    def test_chart_spec_value_is_a_problem(self):
        page = panel('<div class="ck-chart"></div><script type="application/json">{"type":"bars","rows":[{"label":"a","value":3}]}</script>')
        self.assertEqual(len(L.problems_in(page)), 1)

    def test_chart_axis_range_draws_tick_numbers(self):
        page = panel('<div data-chart><script type="application/json">{"type":"plane","x":{"min":-4,"max":4,"label":"value"},'
                     '"y":{"min":0,"max":1.1},"shapes":[{"k":"path","pts":[[0,0],[1,1]]}]}</script></div>')
        self.assertEqual(len(L.problems_in(page)), 1)

    def test_no_numbers_is_fine(self):
        page = panel('<svg viewBox="0 0 10 10"><text x="1" y="2">input</text><path d="M0 0L9 9"/></svg>')
        self.assertEqual(L.problems_in(page), [])

    def test_title_caption_and_attributes_do_not_count(self):
        page = panel('<svg viewBox="0 0 400 230" aria-label="Six tokens, 2 rows"><circle cx="40" cy="170" r="16"/></svg>',
                     head="Step 1 of 3", cap="Lecture 16 of 2024, slide 12.")
        self.assertEqual(L.problems_in(page), [])

    def test_house_drawing_marks_do_not_count(self):
        page = ('<figure class="art-fig"><figcaption class="art-fig__head"><span>One field</span><span class="art-chip">Illustrative</span></figcaption>'
                '<div class="art-fig__pad art"><svg><polygon points="1,2 3,4"/><circle class="mk"/><text class="mkt" x="1" y="2">1</text></svg></div>'
                '<ol class="art-fig__marks"><li><span class="art-fig__mk">1</span><span>The window.</span></li></ol>'
                '<p class="art-fig__cap">Its heights are not data.</p></figure>')
        self.assertEqual(L.problems_in(page), [])

    def test_house_drawing_with_a_number_is_a_problem(self):
        page = ('<figure class="art-fig"><figcaption class="art-fig__head"><span>A bill</span><span class="art-chip">Illustrative</span></figcaption>'
                '<div class="art-fig__pad art"><svg><text x="1" y="2">$40</text></svg></div></figure>')
        self.assertEqual(L.problems_in(page), ["A bill"])

    def test_other_labels_are_not_checked(self):
        page = panel('<svg><text>0.40</text></svg>', chip=R.chip("Assumed"))
        self.assertEqual(L.problems_in(page), [])

    def test_worked_example_with_numbers_is_a_problem(self):
        page = (f'<section class="ck-ledger il"><header><h4>One step by hand</h4>{ILL}</header>'
                '<p class="ck-il">An illustration, not from the lecture</p><ol><li><div>x = 2.5</div></li></ol></section>')
        self.assertEqual(L.problems_in(page), ["One step by hand"])


class Ordinals(unittest.TestCase):
    def test_step_numbers_and_marks_do_not_count(self):
        body = ('<svg><circle r="9"/><text>1</text><text>1 · INFLOW</text><circle r="9"/><text>2</text><text>2 · BODY</text>'
                '<text>3</text><text>3 · MESH</text></svg>')
        self.assertEqual(L.problems_in(panel(body)), [])

    def test_ordinal_names_in_a_chart_spec_do_not_count(self):
        body = '<script type="application/json">{"rows":[{"label":"image 1"},{"label":"image 2"},{"label":"Step 3"}]}</script>'
        self.assertEqual(L.problems_in(panel(body)), [])

    def test_values_beside_ordinals_still_count(self):
        body = '<script type="application/json">{"rows":[{"label":"piece 1","value":0.9},{"label":"piece 2","value":0.6}]}</script>'
        self.assertEqual(len(L.problems_in(panel(body))), 1)

    def test_data_labels_that_are_not_a_1_to_n_run_count(self):
        self.assertEqual(len(L.problems_in(panel('<svg><text>3</text><text>5</text><text>8</text></svg>'))), 1)

    def test_numbered_headings_and_codes_do_not_count(self):
        body = ('<script type="application/json">{"type":"tree","root":{"label":"Deep Survey 04: Alignment","children":'
                '[{"label":"1. Plain-English Question"},{"label":"2. What Happens"},{"label":"CS294 L3"},{"label":"5-Rung Why-Ladder"},'
                '{"label":"2 more parts follow on the page"}]}}</script>')
        self.assertEqual(L.problems_in(panel(body)), [])

    def test_more_names_do_not_count(self):
        body = ('<svg><text data-l="sheet-no" x="1" y="1">W2</text><text>Pillar 3</text><text>S3 → S2 → S1</text>'
                '<text>C1–C5 and CS249r</text><text>2. 5-Rung Why-Ladder</text></svg>')
        self.assertEqual(L.problems_in(panel(body)), [])

    def test_a_count_in_a_heading_still_counts(self):
        self.assertEqual(len(L.problems_in(panel('<svg><text>The 150 pinned sources</text></svg>'))), 1)

    def test_house_kit_pill_is_read(self):
        fig = ('<figure><svg><text>42 people</text></svg><figcaption>'
               '<span class="hk-pill hk-label" data-hk-label>Illustrative</span></figcaption></figure>')
        self.assertEqual(len(L.problems_in(fig)), 1)
        self.assertEqual(L.problems_in(fig.replace(">Illustrative<", ">Assumed<")), [])

    def test_numbered_keys_with_spaces_or_colon_do_not_count(self):
        body = '<svg><text>1  The task</text><text>2  The check</text><text>1: Agents and reasoning</text></svg>'
        self.assertEqual(L.problems_in(panel(body)), [])
        self.assertEqual(len(L.problems_in(panel('<svg><text>ratio 3:4</text></svg>'))), 1)

    def test_entities_are_not_digits(self):
        self.assertEqual(L.problems_in(panel('<svg><text>in &#8212; out</text></svg>')), [])


class Command(unittest.TestCase):
    def test_exit_code_and_count(self):
        with tempfile.TemporaryDirectory() as d:
            site = Path(d)
            (site / "a.html").write_text(panel('<svg><text>12</text></svg>'))
            (site / "b.html").write_text(panel('<svg><text>no data</text></svg>'))
            (site / "kit").mkdir()
            (site / "kit" / "gallery.html").write_text(panel('<svg><text>99</text></svg>'))
            self.assertEqual(L.main([str(site), "--count"]), 1)
            (site / "a.html").write_text(panel('<svg><text>none</text></svg>'))
            self.assertEqual(L.main([str(site)]), 0)


if __name__ == "__main__":
    unittest.main()
