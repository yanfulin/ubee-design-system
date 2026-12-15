---
name: ubee-design
description: Ubee Interactive brand design system for building PowerPoint decks (.pptx) and HTML pages or HTML slides in Ubee style, with the official template, logo, colours, fonts and confidentiality footer. Use whenever someone asks for an Ubee presentation, deck, slides, one-pager, report page, dashboard or any document that should look like Ubee, or mentions the Ubee template, Ubee logo or Ubee brand.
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
