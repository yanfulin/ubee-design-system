# Ubee design system: instructions for AI coding agents

This repository holds the Ubee Interactive brand kit for slides and web pages, packaged as an Agent Skill.

When a user asks for an Ubee presentation, deck, slides, one-pager, report page, dashboard or anything in Ubee style:

1. Read `skills/ubee-design/SKILL.md` and follow it. It points to the template, logos, tokens and builder scripts.
2. For PowerPoint, use `skills/ubee-design/scripts/ubee_pptx.py` (python-pptx) on `skills/ubee-design/assets/templates/ubee-template.pptx`. Use `scripts/ubee-pptxgenjs.js` only when Python is not available.
3. For HTML, start from `skills/ubee-design/html/starter-page.html` or `starter-slides.html` and `skills/ubee-design/tokens/ubee.css`.
4. Read `skills/ubee-design/references/design-guide.md` for colour, type, layout and chart rules before a large piece of work.
5. Render the result to images and check it before you hand it over.

Key rules: navy `#093C4D` and orange `#F89D1B`, Open Sans, slide titles `#606060` 24 pt bold, one logo only (it is in the slide background), and the footer "{year} © Ubee Interactive, Inc. Proprietary and Confidential. All rights reserved." on inner slides.

## Working on this repository itself

- `skills/ubee-design/` is the single source for every tool (Claude, Codex, Gemini, others). Keep it self-contained: no paths outside it.
- After changing tokens or scripts, rebuild the examples with `python3 examples/build_sample_deck.py` and `node examples/build_sample_deck.js`, render them, and check the images.
- Brand assets are confidential company material. Do not publish this repository or its files outside Ubee.
