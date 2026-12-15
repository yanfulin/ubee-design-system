# Ubee design system (single-file version)

Paste this whole file into your AI assistant, or attach it, and say: "Use these Ubee design rules for everything I ask you to make in this chat."
For PowerPoint, also attach skills/ubee-design/assets/templates/ubee-template.pptx and ask the assistant to build on it.
For HTML, also attach skills/ubee-design/tokens/ubee.css and skills/ubee-design/assets/logo/ubee-logo-tagline-transparent.png.

---


# Ubee design system

Everything needed to make Ubee-branded slides and web pages. Paths below are relative to this skill folder.

## What is here

| Path | Use it for |
|---|---|
| `assets/templates/ubee-template.pptx` | The official 16:9 PowerPoint template (13 layouts). Always build .pptx on it. |
| `assets/backgrounds/bg-title.jpg`, `bg-section.jpg`, `bg-content.jpg` | Slide backgrounds (1920x1080). The Ubee logo is already in them. |
| `assets/logo/ubee-logo-tagline-transparent.png` | Main logo with "let's make it easy", for HTML headers and documents. |
| `assets/logo/ubee-logo-stacked-transparent.png` | Small stacked logo, for tight spaces. |
| `tokens/tokens.json` | Colours, fonts, sizes, slide geometry, footer text. Source of truth. |
| `tokens/ubee.css` | CSS variables and ready classes for pages (`.ubee-page`) and 16:9 HTML slides (`.ubee-slide`). |
| `scripts/ubee_pptx.py` | python-pptx builder on the real template layouts. **Preferred for .pptx.** |
| `scripts/ubee-pptxgenjs.js` | pptxgenjs (Node) builder with matching masters. |
| `html/starter-page.html`, `html/starter-slides.html` | Copy-and-fill HTML starters. |
| `references/design-guide.md` | Full rules: palette use, typography, layout grid, charts, tables, writing style. Read it before a large deck. |

## How to make a PowerPoint deck

1. Plan the storyline first: one message per slide, written as the slide title.
2. Build with `scripts/ubee_pptx.py` (needs `pip install python-pptx`):

```python
import sys; sys.path.insert(0, "<this skill folder>/scripts")
from ubee_pptx import UbeeDeck
d = UbeeDeck()                                      # opens the template, removes its sample slides
d.title_slide("Deck title", "Presenter | Month Year")
d.agenda(["Topic one", "Topic two", "Topic three"])
d.section("Topic one")
d.bullets("Message-style title", ["Point", ("Sub point", 1), "Point"])
d.two_column("Compare", ["..."], ["..."], left_heading="Option A", right_heading="Option B")
d.table("Title", [["Header", "Value"], ["Row", "$10"]], note="Source: ...")
d.kpis("Title", [("42%", "label"), ("$3.1M", "label")])
d.image("Title", "chart.png", caption="Source: ...")
s = d.blank("Custom slide title")                  # then add your own shapes inside the content area
d.closing("Thank you")
d.save("deck.pptx")
```

   If Python is not available, use `scripts/ubee-pptxgenjs.js` (`npm install pptxgenjs`); it has the same helpers (`titleSlide`, `agenda`, `section`, `bullets`, `twoColumn`, `table`, `kpis`, `image`, `blank`, `closing`).
3. Custom shapes go inside the content area: x 0.30 in, y 1.25 in, width 12.75 in, height 5.50 in. Keep clear of the footer (y > 6.9 in) and of the logo in the top-right corner.
4. Check your work: render to images (`soffice --headless --convert-to pdf deck.pptx`, then `pdftoppm -r 50 -png deck.pdf p`) and look at every slide for overflow, overlaps and empty space before you hand it over.

## How to make an HTML page or HTML slides

- Start from `html/starter-page.html` (document, one-pager, report, dashboard) or `html/starter-slides.html` (1280x720 slides that match the deck).
- Link `tokens/ubee.css`, or inline its contents when the page must be a single file. Use the `ubee-` classes: `.ubee-header`, `.ubee-table`, `.ubee-card`, `.ubee-kpi`, `.ubee-callout`, `.ubee-badge.go|caution|stop`, `.ubee-footer`.
- For a single self-contained file, embed the logo as a base64 data URI.
- Show the logo once, in the header. Keep the confidentiality footer on internal pages.

## Brand rules that always apply

- **Colours:** navy `#093C4D` and orange `#F89D1B` are the brand pair; gold `#FFC20F` is a highlight only. Slide titles are grey `#606060`, body text black, muted text `#7F7F7F`. Use orange for accents (bullets, one highlighted number, a rule), never for large fills or body text.
- **Fonts:** Open Sans (titles bold). Fallback Arial. Traditional Chinese text: Microsoft JhengHei.
- **Logo:** never redraw, recolour, stretch, crop or add effects. On slides it is already in the background, so do not add a second one.
- **Footer** on every slide except the cover and the closing slide: `{current year} © Ubee Interactive, Inc. Proprietary and Confidential. All rights reserved.` plus the page number on the right.
- **Titles** are short messages in sentence case (for example "Wi-Fi 7 cuts coverage tickets by 30%"), left-aligned, one line.
- **Density:** at most about 6 bullets per slide and 2 levels. Body 16 to 18 pt, never below 12 pt (tables and footnotes 10 to 12 pt).
- **Name:** write "Ubee" or "Ubee Interactive" (capital U, rest lower case). The wordmark in the logo is lower case; text is not.
- Material made with this skill is internal and confidential unless someone in charge says otherwise.

---

# Ubee design guide

Detailed rules behind `SKILL.md`. Values come from `tokens/tokens.json`; where the guide says *derived*, the value is not in the official template and is a suggestion that fits the palette.

## 1. Sources

- `Ubee powerpoint template.pptx` (2026): the template bundled as `assets/templates/ubee-template.pptx`.
- `Ubee New PPT Template-New font 20241206.pptx` (2024 official template): same backgrounds, Open Sans titles, orange `#FF9511` bullets.
- Logo files `ubee_logo.png` and `ubee_interactive_logo.jpg`.

## 2. Colour

| Role | Token | Hex | Use |
|---|---|---|---|
| Brand navy | `brand.navy` | `#093C4D` | Headings on pages, table headers, KPI numbers, chart series 1 |
| Deep navy | `brand.navy-deep` | `#002C39` | Dark backgrounds, text on light tints |
| Brand orange | `brand.orange` | `#F89D1B` | Accents, highlight series, rules, one key number |
| Gold | `brand.gold` | `#FFC20F` | Small highlights only |
| Bullet orange | `brand.bullet` | `#FF9511` | Bullet markers (as in the template master) |
| Title grey | `text.title` | `#606060` | Slide titles |
| Body | `text.body` | `#000000` | Body text on slides |
| Secondary | `text.secondary` | `#404040` | Sub bullets, labels *(derived)* |
| Muted | `text.muted` | `#7F7F7F` | Footer, captions, sources |
| Subtle | `surface.subtle` | `#F4F6F7` | Zebra rows, card fill *(derived)* |
| Tint | `surface.tint` | `#E6EEF1` | Callout fill *(derived)* |
| Line | `surface.line` | `#D9DEE1` | Borders, gridlines *(derived)* |
| Go / caution / stop | `status.*` | `#2E8B57` / `#F89D1B` / `#D64541` | Status badges only *(derived)* |

Rules
- About 60% white space, 30% navy and grey text, 10% orange.
- Never put orange text on white for body copy (contrast too low); orange is for markers, bars and large numbers only.
- White text only on navy or deep navy.

## 3. Charts

- Series order: navy `#093C4D`, orange `#F89D1B`, slate `#5B8A9A`, gold `#FFC20F`, grey `#9AA5AB`, rust `#C2672B` *(derived)*.
- Highlight one series in orange and keep the rest navy or grey when you make a point about one item.
- No 3D, no shadows, no gradients. Light gridlines (`#D9DEE1`) or none. Label data directly where you can, and drop the legend.
- Put the source under the chart in 10 pt muted grey.

## 4. Typography

| Element | Slides | Pages |
|---|---|---|
| Cover title | 40 to 44 pt, grey `#606060`, right-aligned (template layout) | - |
| Section title | 36 pt grey, centred | - |
| Slide title | 24 pt Open Sans Bold, `#606060`, left | - |
| Page H1 | - | 30 px bold navy |
| Page H2 | - | 21 px bold grey with a 4 px orange left rule |
| Body | 16 to 18 pt | 15 to 16 px |
| Table | 11 to 12 pt | 14 px |
| Caption, source, footer | 9 to 10 pt muted | 11 to 13 px muted |

Font stack: `"Open Sans", Arial, Helvetica, "Microsoft JhengHei", "PingFang TC", "Noto Sans TC", sans-serif`.

## 5. Slide geometry (16:9, 13.333 x 7.5 in)

| Zone | x | y | w | h (inches) |
|---|---|---|---|---|
| Title | 0.30 | 0.20 | 10.80 | 0.65 |
| Content | 0.30 | 1.25 | 12.75 | 5.50 |
| Footer text | 0.30 | 6.95 | 7.50 | 0.40 |
| Page number | 10.05 | 6.95 | 3.00 | 0.40 (right-aligned) |
| Logo (in background) | top-right corner, keep x > 11.2 and y < 0.9 clear | | | |

Two columns: each 6.25 in wide with a 0.3 in gutter (template "Two Content" layout).

## 6. Template layouts (`ubee-template.pptx`)

Title Slide, Title and Content, Section Header, Two Content, Comparison, Title Only, Blank, Contents, Content with Caption, Picture with Caption, 1_Section Header, 副标题页, Blank Inner Page(W). The template opens with 4 sample slides; `ubee_pptx.py` removes them.

## 7. Slide patterns

- **Cover:** title plus "Presenter | Month Year". No footer.
- **Contents:** numbered list, numbers in orange, items in navy.
- **Section divider:** one short phrase.
- **Message slide:** title states the takeaway; body proves it (bullets, chart, or table).
- **KPI row:** 2 to 4 tiles, number large in navy, label under it, first tile's top bar orange.
- **Comparison:** two columns with navy bold headings and an orange rule.
- **Closing:** "Thank you" or next steps, cover layout.

## 8. Tables

Navy header row with white bold text, zebra rows in `#F4F6F7`, thin `#D9DEE1` borders, numbers right-aligned, units in the header, source line under the table.

## 9. Writing style

- Sentence case for titles and headings.
- One idea per bullet, no full stops on short fragments, parallel wording.
- Numbers: `$1.2M`, `25%`, `Q3 2027`, `2.4x`.
- Company name: "Ubee" or "Ubee Interactive".
- Internal decks keep the "Proprietary and Confidential" footer. Remove internal-only data before anything goes to a customer.

## 10. Checklist before you hand over

- [ ] Every slide has a message title, and no text overflows its box.
- [ ] Footer and page number on all inner slides; none on cover and closing.
- [ ] Only one logo per slide (the one in the background).
- [ ] Colours come from the palette above; orange is used sparingly.
- [ ] Rendered and checked as images.
