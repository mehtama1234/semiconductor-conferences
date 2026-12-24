"""Readable articles backed by the existing adjudicated evidence, without clipping."""
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

try:
    from scripts.research_explanations import explanation_sections
    from scripts.subtheme_explanations import explain
except ModuleNotFoundError:
    from research_explanations import explanation_sections
    from subtheme_explanations import explain


def name(value):
    readable = str(value).replace('_', ' ').replace('-', ' ').capitalize()
    return re.sub(r'\b(ai|eda|llm|rtl|hls|fpga|rf|pim|ecc|dac|isca|iccad)\b', lambda m: m[0].upper(), readable, flags=re.I)


def text(value):
    if value is None or value == '' or value == []:
        return 'Not established in the captured evidence.'
    if isinstance(value, list):
        return '\n\n'.join(text(item) for item in value)
    if isinstance(value, dict):
        return '\n\n'.join(f'**{name(k)}:** {text(v)}' for k, v in value.items())
    return str(value).strip()


CORRECTION_FIELDS = {
    'problem', 'method_or_artifact', 'workload_or_benchmark',
    'hardware_or_process_assumptions', 'baselines', 'metrics', 'limits',
    'evidence_url', 'evidence_locators', '_page_source_tier',
}


def apply_editorial_corrections(root, rows):
    """Update reading cards without overwriting historical adjudication inputs."""
    path = root / 'data/editorial-paper-corrections-v1.json'
    if not path.exists():
        return rows
    register = json.loads(path.read_text())
    if register.get('schema') != 'editorial-paper-corrections.v1':
        raise ValueError('Unsupported editorial correction schema')
    known = {row['paper_id'] for row in rows}
    corrections = {}
    for entry in register['rows']:
        paper_id = entry['paper_id']
        if paper_id not in known or paper_id in corrections:
            raise ValueError(f'Unknown or duplicate correction target: {paper_id}')
        if set(entry['fields']) != CORRECTION_FIELDS:
            raise ValueError(f'Correction must supply a complete evidence card: {paper_id}')
        if not entry.get('review_date') or not entry.get('reason'):
            raise ValueError(f'Correction lacks provenance: {paper_id}')
        corrections[paper_id] = entry
    corrected = []
    for row in rows:
        entry = corrections.get(row['paper_id'])
        if entry is None:
            corrected.append(row)
            continue
        updated = dict(row)
        updated.update(entry['fields'])
        updated['_editorial_correction'] = entry
        updated['_original_evidence'] = row.get('_original_evidence') or {key: row.get(key) for key in sorted(CORRECTION_FIELDS)}
        corrected.append(updated)
    return corrected


def evidence_card(row, level=3, assessments=()):
    lines = [f'<span id="paper-{row["paper_id"]}"></span>', '', f'{"#" * level} {row["title"]}', '',
             f'{row["conference_id"].upper()} {row["analysis_edition"]} · Record: `{row["paper_id"]}`', '']
    if row.get('_explanation_anchor'):
        lines += [f'[Read the step-by-step explanation](#{row["_explanation_anchor"]})', '']
    correction = row.get('_editorial_correction')
    if correction:
        lines += ['**Updated source-backed reading card**', '',
                  f'Reviewed {correction["review_date"]}. {correction["reason"]}', '',
                  'This editorial correction updates the current reading view and connected dossiers, not the historical adjudication or scientific acceptance status. The original captured fields are preserved below.', '',
                  '[Correction register](../../data/editorial-paper-corrections-v1.json)', '']
    for label, key in [('Problem:', 'problem'), ('Mechanism / artifact:', 'method_or_artifact'),
                       ('Workload — the work tested:', 'workload_or_benchmark'),
                       ('Hardware and manufacturing assumptions:', 'hardware_or_process_assumptions'),
                       ('Baseline — the comparison method:', 'baselines'),
                       ('Reported measurements:', 'metrics'), ('Limits on the conclusion:', 'limits')]:
        lines += [f'**{label}**', '', text(row.get(key)), '']
    tier = row.get('_page_source_tier', row.get('classification_confidence', 'unknown'))
    lines += ['**Source and location**', '', f'Evidence tier: {name(tier)}. This is the stored source classification; the location and limits below determine what was actually read.', '']
    if row.get('evidence_url'):
        lines += [f'[Open the recorded source]({row["evidence_url"]})', '']
    else:
        lines += ['A source URL has not been recorded.', '']
    locator = row.get('evidence_locators') or row.get('evidence_locator') or row.get('source_locator')
    lines += [text(locator) if locator else 'An exact page, section, or table location has not been recorded. Page-level verification remains open.', '']
    if correction:
        lines += ['<details markdown="1">', '<summary>Original captured fields — superseded for this reading card</summary>', '',
                  text(row['_original_evidence']), '', '</details>', '']
    for index, assessment in assessments:
        lines += ['#### Additional source assessment', '',
                  f'This separately recorded check is dated {index.get("capture_date", "date unspecified")}. It supplements the original record above and retains its own scope and uncertainty.', '',
                  f'[Assessment record](../../{index["path"]})', '']
        if index.get('source_url'):
            lines += [f'[Assessed source]({index["source_url"]})', '']
        for field in ('extraction_scope', 'identity_status', 'conditions', 'platform', 'metrics', 'interpretation_limits', 'remaining_unknowns', 'headline_metric_status', 'independent_review_status'):
            if assessment.get(field):
                lines += ['**' + name(field) + '**', '', text(assessment[field]), '']
    return lines


def theme_article(theme, label, items, selected, root=None):
    lines = [f'# {label}', '', f'This article explains the subject first. Then it links to the {len(items)} papers on it in the selected research sample.', '',
             'A subtheme is a group of closely related technical problems. A mechanism is the specific change that a paper proposes. The explanation below describes the subject. The linked paper records say what evidence each paper has.', '', '[Definitions used in the paper records](../reading-guide-v1.md)', '']
    lines += explanation_sections(theme)
    if root is not None:
        editorial = Path(root) / 'reports/theme-editorial' / f'{theme}.md'
        if editorial.exists():
            lines += [editorial.read_text().strip(), '']
    lines += ['## Subthemes and how to study them', '',
              'Each link opens a subtheme page with its paper records. Explanatory depth varies from paper to paper. Some papers have a long explanation of their own. Others have only a short note or an evidence card. Every page still shows where in the source each fact came from, and which test conditions are still unknown.', '']
    groups = defaultdict(list)
    for row in items:
        groups[row['subtheme_id']].append(row)
    for sub, subset in sorted(groups.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        lines += [f'### [{name(sub)}](../observed-subthemes/{sub}.md)', '',
                  f'{len(subset)} selected records in this theme. Start with [{subset[0]["title"]}](../observed-subthemes/{sub}.md).', '']
    lines += ['## Representative source-backed records', '',
              'The papers below come from each conference in the sample. Where a dated correction is on record, this list uses it. A correction makes the current reading more accurate. It does not change the earlier recorded decision about the paper. It also does not mean that an outside reviewer has accepted the paper. Each paper link opens that paper\'s evidence card.', '',
              '## Paper cards: what changes and where it stops', '']
    for row in selected:
        lines += [f'- [{row["title"]}](../observed-subthemes/{row["subtheme_id"]}.md#paper-{row["paper_id"]}) — {row["conference_id"].upper()} {row["analysis_edition"]}.']
    lines += ['', '## What the evidence supports', '',
              'These records name each proposed method and the test conditions recorded for it. Read a reported improvement together with four things: what it was compared against, the input size, the hardware, and the result quality it had to reach. An empty field is a gap in the evidence. A filled field can also say that the source did not state a detail.', '',
              '## Limits and next evidence', '',
              'The selected sample does not hold equal numbers of papers from each conference or from each kind of source. So it cannot show how fast a subject is growing. A trend over time needs the same count repeated across comparable years. Each of those years must use the same rules for which papers are included and how deeply they are read.', '',
              'Every linked evidence article keeps these parts in full: the Problem: and Mechanism / artifact: fields, the baseline the method was compared against, the limitations, the source URL and the place in the source. Where a record says a check is still open, the full paper text and an independent review are still needed.', '',
              '[Research directions](../directions/README.md) · [All observed subthemes](../expanded-taxonomy-v1.md)', '']
    return lines


def subtheme_article(spec, items, selected):
    lines = [f'# {spec["label"]}', '', 'This article groups several related subjects to explain a shared design question.', '']
    for heading, paragraph in zip(['The problem', 'What changes in the design', 'How to establish an improvement'], spec['plain']):
        lines += ['## ' + heading, '', paragraph, '']
    # Include the complete foundational explanation for the principal parent.
    lines += explanation_sections(spec['theme_ids'][0])
    lines += ['## The individual subjects', '', f'The grouping contains {len(items)} selected records. Read its individual subjects below; their boundaries can overlap.', '']
    for sub in spec['subtheme_ids']:
        if any(r['subtheme_id'] == sub for r in items):
            lines += [f'- [{name(sub)}](../observed-subthemes/{sub}.md)']
    lines += ['', '## Technical cards', '', 'Evidence tier and exact source locations are provided in each linked article. The article preserves full recorded text, including limits and baselines.', '']
    for row in selected:
        lines += [f'- [{row["title"]}](../observed-subthemes/{row["subtheme_id"]}.md#paper-{row["paper_id"]})']
    lines += ['', '## Limits and next evidence', '',
              'This is a cross-cutting grouping within the selected sample. Its count measures the records included by the grouping rule. Comparing methods requires the same workload, answer quality, hardware limits, and total evaluation budget. Open the individual records before treating a shared subject as a common result.', '',
              '[Research directions](../directions/README.md) · [Complete subtheme index](../expanded-taxonomy-v1.md)', '']
    return lines


def build_observed(root, rows):
    out = root / 'reports/observed-subthemes'
    out.mkdir(parents=True, exist_ok=True)
    groups = defaultdict(list)
    assessments = defaultdict(list)
    index_path = root / 'data/supplementary-assessment-index-v1.json'
    if index_path.exists():
        for index in json.loads(index_path.read_text())['rows']:
            assessment = json.loads((root / index['path']).read_text())
            assessments[index['paper_id']].append((index, assessment))
    for row in apply_editorial_corrections(root, rows):
        groups[row['subtheme_id']].append(row)
    for sub, items in sorted(groups.items()):
        themes = sorted({r['theme_id'] for r in items})
        record_label = 'record' if len(items) == 1 else 'records'
        coverage_limit = (
            'This subject has one paper. One paper supports a case study. It does not show that the idea recurs, and it does not show a long-term trend.'
            if len(items) == 1 else
            'Several papers in this selected sample let their mechanisms be compared. On their own, they do not show that the idea recurs across years. They also do not show a long-term trend.'
        )
        lines = [f'# {name(sub)}', '',
                 f'This subject has {len(items)} {record_label} in the selected sample. This page first explains where the subject fits. Then it shows every paper record in full, with no measurement or limitation shortened.', '',
                 '[Definitions used in the paper records](../reading-guide-v1.md)', '', '## Understand the parent subject first', '']
        for theme in themes:
            lines += [f'- [{name(theme)}](../themes/{theme}.md)']
        editorial = root / 'reports/subtheme-editorial' / f'{sub}.md'
        editorial_text = editorial.read_text() if editorial.exists() else ''
        lines += [''] + (editorial_text.splitlines() + [''] if editorial_text else explain(sub))
        lines += ['## Compare the results carefully', '',
                  'First find the inputs and the output quality that is required. Then find the resource that runs short: time, memory, communication, energy, circuit area, or correctness coverage (how much of the correct behaviour is checked). Ask which part of the method lowers that cost, and which new cost it adds. Compare two numbers only when the two experiments keep these conditions close enough to match.', '',
                  'A conference description can explain the proposal and leave out the full experiment. A link to an author\'s preprint may have been coded from its abstract alone. The label for the kind of source does not show that every table was read. Where a location in the source is missing, the records below say so.', '',
                  '## Complete captured evidence', '',
                  'These are evidence records. They do not replace the explanations above. Each record keeps its problem, proposed method, measurements, comparison conditions and source limits. A filled-in record does not show that its mechanism has been fully explained. It also does not show that anyone outside the project has checked it.', '']
        for row in items:
            card_row = dict(row)
            anchor = f'explanation-{row["paper_id"]}'
            if f'<span id="{anchor}"></span>' in editorial_text:
                card_row['_explanation_anchor'] = anchor
            lines += evidence_card(card_row, assessments=assessments[row['paper_id']])
        lines += ['## What remains to establish', '',
                  'Before a reported gain is applied more widely, four things must be known: the workload, what it was compared against, the resource budget, and where in the source each fact is. ' + coverage_limit, '',
                  '[All subthemes](../expanded-taxonomy-v1.md) · [Research directions](../directions/README.md)', '']
        (out / f'{sub}.md').write_text('\n'.join(lines))
    return len(groups)
