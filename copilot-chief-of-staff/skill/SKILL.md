---
name: weekly-status-report
description: Creates my weekly status report as a PowerPoint deck from the bundled template assets/status-template.pptx. Use this whenever I ask for my weekly status report or Friday report.
---

# Weekly status report

## Goal
Turn my last 7 days of work into a short, clear status deck for my manager.

## Gather (Monday 00:00 to now)
- My sent and received email, and the configured Teams channels.
- Group everything by project or workstream. Use the project names that appear in subjects and channels.
- Only use facts you can link to a source. Never invent numbers, dates or decisions.

## Template
Always build the deck from `assets/status-template.pptx`. Never create a new design, never change the
theme, colours or fonts. The template has six sample slides (one per layout); they show the intended
style and must be removed from the final file.

| Slide | Layout name            | Placeholders to fill                              |
|-------|------------------------|---------------------------------------------------|
| 1     | Status - Title         | Title, Subtitle, Author                           |
| 2     | Status - Highlights    | Title, Body                                       |
| 3     | Status - Workstreams   | Title (+ one table you add, see below)            |
| 4     | Status - Risks         | Title, Body                                       |
| 5     | Status - Decisions     | Title, Decisions Made, Decisions Needed           |
| 6     | Status - Next Week     | Title, Body                                       |

Body placeholders already have bullets: add one paragraph per item, never type a bullet character.

## How to build it (python-pptx)
```python
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR
from pptx.oxml.ns import qn

prs = Presentation("assets/status-template.pptx")
layouts = {l.name: l for l in prs.slide_layouts}
samples = list(prs.slides._sldIdLst)              # the 6 sample slides, removed at the end

def add(layout_name, values):
    layout = layouts[layout_name]
    slide = prs.slides.add_slide(layout)
    idx = {ph.name: ph.placeholder_format.idx for ph in layout.placeholders}
    for name, value in values.items():
        tf = slide.placeholders[idx[name]].text_frame
        items = value if isinstance(value, list) else [value]
        tf.text = items[0]
        for item in items[1:]:
            tf.add_paragraph().text = item
    return slide

def table(slide, rows, col_widths):
    """rows[0] is the header. Each cell: str, or (str, 'RRGGBB') for coloured bold text,
    or (str, 'RRGGBB', url) for a hyperlink."""
    shape = slide.shapes.add_table(len(rows), len(col_widths), Inches(0.6), Inches(1.75),
                                   Inches(sum(col_widths)), Inches(0.72 * len(rows)))
    t = shape.table
    # "No Style, No Grid": no white borders, cells get our own fill
    t._tbl.tblPr.find(qn("a:tableStyleId")).text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"
    for i, w in enumerate(col_widths):
        t.columns[i].width = Inches(w)
    for r, row in enumerate(rows):
        t.rows[r].height = Inches(0.72)
        for c, val in enumerate(row):
            cell = t.cell(r, c)
            cell.fill.solid(); cell.fill.fore_color.rgb = RGBColor(0x1C, 0x2B, 0x52)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = cell.margin_right = Inches(0.15)
            text, color, url = (val, None, None) if isinstance(val, str) else (list(val) + [None])[:3]
            p = cell.text_frame.paragraphs[0]
            run = p.add_run(); run.text = text
            run.font.name = "Calibri"; run.font.size = Pt(13 if r == 0 else 16)
            run.font.color.rgb = RGBColor.from_string("22D3EE" if r == 0 else (color or "FFFFFF"))
            run.font.bold = r == 0 or color is not None
            if url:
                run.hyperlink.address = url
    return t

# ... add the six slides ...

for sld in samples:                                 # remove sample slides
    prs.part.drop_rel(sld.rId)
    prs.slides._sldIdLst.remove(sld)
prs.save("Status Report W<week>-<year>.pptx")
```

## Slide content (in this order)
1. **Status - Title**: Title "Weekly Status Report", Subtitle "Week <ISO week number>, <year>", Author = my name and role.
2. **Status - Highlights**: Title "Highlights of the week". 3–5 results of the week (results, not activities).
3. **Status - Workstreams**: Title "Progress by workstream". Add one table with the `table()` helper,
   column widths 3.3 / 1.9 / 6.93 inches: Workstream | Status | Update. Header row + one row per workstream, max 6 rows.
   Status text with colour: "● On track" (22C55E), "● At risk" (F59E0B), "● Blocked" (EF4444).
4. **Status - Risks**: Title "Risks & blockers". Per risk one short line "Risk – Impact – Need from whom, by when".
   If none: "No blockers this week".
5. **Status - Decisions**: Title "Decisions & asks". Decisions Made = decisions this week.
   Decisions Needed = decisions I need from my manager. If empty: "None this week". Max 4 bullets per column.
6. **Status - Next Week**: Title "Next week". 3–5 planned priorities.

## Rules
- Exactly these 6 slides. Max 6 bullets per placeholder, max 12 words per bullet.
- File name: `Status Report W<week>-<year>.pptx`.
- After the deck, reply in chat with a 3-line summary and the list of sources you used.
