#!/usr/bin/env python3
"""
ubee_pptx.py - build PowerPoint decks on the official Ubee template with python-pptx.

    pip install python-pptx
    from ubee_pptx import UbeeDeck
    deck = UbeeDeck()                                   # opens assets/templates/ubee-template.pptx
    deck.title_slide("Wi-Fi 7 Gateway Plan", "Product Line Management | Dec 2026")
    deck.agenda(["Market", "Product", "Roadmap", "Next steps"])
    deck.section("Market")
    deck.bullets("Why now", ["Point one", ("Sub point", 1), "Point two"])
    deck.two_column("Options", ["Left bullets"], ["Right bullets"], left_heading="A", right_heading="B")
    deck.table("Pricing", [["SKU", "Price"], ["X1", "$99"]])
    deck.kpis("Results", [("42%", "share"), ("$3.1M", "revenue")])
    deck.image("Board photo", "photo.png")
    deck.closing("Thank you")
    deck.save("out.pptx")

Every slide uses a real layout from the template, so the background, logo, fonts,
footer and page number are the template's own. Do not add another logo on top.
"""
from __future__ import annotations

import copy
import datetime as _dt
import json
import os
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt, Emu

HERE = Path(__file__).resolve().parent
SKILL = HERE.parent
TEMPLATE = SKILL / "assets" / "templates" / "ubee-template.pptx"
TOKENS = json.loads((SKILL / "tokens" / "tokens.json").read_text(encoding="utf-8"))


def _hex(name: str) -> RGBColor:
    group, key = name.split(".")
    return RGBColor.from_string(TOKENS["color"][group][key]["value"].lstrip("#"))


NAVY = _hex("brand.navy")
ORANGE = _hex("brand.orange")
BULLET = _hex("brand.bullet")
TITLE_GREY = _hex("text.title")
TEXT = _hex("text.body")
TEXT2 = _hex("text.secondary")
MUTED = _hex("text.muted")
SUBTLE = _hex("surface.subtle")
LINE = _hex("surface.line")
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = TOKENS["font"]["body"]["value"]          # Open Sans
CJK_FONT = TOKENS["font"]["cjk"]["value"]       # Microsoft JhengHei

L = TOKENS["layout"]
CONTENT = L["content"]                          # x, y, w, h in inches
FOOTER_TEXT = TOKENS["text"]["footer"]

# Layout names inside ubee-template.pptx
LAYOUT = {
    "title": "Title Slide",
    "content": "Title and Content",
    "section": "Section Header",
    "two": "Two Content",
    "comparison": "Comparison",
    "title_only": "Title Only",
    "blank": "Blank",
    "contents": "Contents",
    "caption": "Content with Caption",
    "picture": "Picture with Caption",
}


class UbeeDeck:
    def __init__(self, template: str | os.PathLike | None = None, year: int | None = None):
        self.prs = Presentation(str(template or TEMPLATE))
        self.year = year or _dt.date.today().year
        self._drop_sample_slides()
        self._layouts = {l.name: l for l in self.prs.slide_layouts}

    # ------------------------------------------------------------------ basics
    def _drop_sample_slides(self):
        sldIdLst = self.prs.slides._sldIdLst
        for sldId in list(sldIdLst):
            self.prs.part.drop_rel(sldId.rId)
            sldIdLst.remove(sldId)

    def _layout(self, key: str):
        return self._layouts[LAYOUT.get(key, key)]

    def _new(self, key: str, footer: bool = True):
        layout = self._layout(key)
        slide = self.prs.slides.add_slide(layout)
        if footer:
            self._copy_footer(slide, layout)
        return slide

    def _copy_footer(self, slide, layout):
        """python-pptx does not copy footer / slide-number placeholders; copy them from the layout."""
        present = {ph.placeholder_format.type for ph in slide.placeholders}
        for ph in layout.placeholders:
            t = ph.placeholder_format.type
            name = str(t)
            if ("FOOTER" in name or "SLIDE_NUMBER" in name) and t not in present:
                el = copy.deepcopy(ph._element)
                slide.shapes._spTree.append(el)
        for shp in slide.placeholders:
            name = str(shp.placeholder_format.type)
            if "FOOTER" in name:
                tf = shp.text_frame
                tf.text = FOOTER_TEXT.format(year=self.year)
            # slide-number placeholders keep the layout's own <a:fld type="slidenum">, which PowerPoint updates.

    @staticmethod
    def _ph(slide, idx):
        for ph in slide.placeholders:
            if ph.placeholder_format.idx == idx:
                return ph
        return None

    @staticmethod
    def _style_run(run, size=None, bold=None, color=None, font=FONT):
        f = run.font
        if font:
            f.name = font
            rPr = run._r.get_or_add_rPr()
            ea = rPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}ea")
            if ea is None:
                ea = rPr.makeelement("{http://schemas.openxmlformats.org/drawingml/2006/main}ea", {})
                rPr.append(ea)
            ea.set("typeface", CJK_FONT)
        if size:
            f.size = Pt(size)
        if bold is not None:
            f.bold = bold
        if color is not None:
            f.color.rgb = color

    def _fill_bullets(self, tf, items, size=18):
        """items: str, or (str, level) tuples. Level 0/1/2."""
        tf.clear()
        tf.word_wrap = True
        first = True
        for it in items:
            text, level = (it, 0) if isinstance(it, str) else it
            p = tf.paragraphs[0] if first else tf.add_paragraph()
            first = False
            p.level = level
            r = p.add_run()
            r.text = text
            self._style_run(r, size=size - 2 * level, color=TEXT if level == 0 else TEXT2)
            p.space_after = Pt(6)

    def _set_title(self, slide, text):
        if slide.shapes.title is not None:
            slide.shapes.title.text = text
            for r in slide.shapes.title.text_frame.paragraphs[0].runs:
                self._style_run(r, font=None)

    def _textbox(self, slide, x, y, w, h, text, size=16, bold=False, color=TEXT, align=PP_ALIGN.LEFT,
                 anchor=MSO_ANCHOR.TOP):
        tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = tb.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = anchor
        tf.margin_left = tf.margin_right = Inches(0.05)
        p = tf.paragraphs[0]
        p.alignment = align
        r = p.add_run()
        r.text = text
        self._style_run(r, size=size, bold=bold, color=color)
        return tb

    # ------------------------------------------------------------------ slide types
    def title_slide(self, title: str, subtitle: str = ""):
        s = self._new("title", footer=False)
        s.shapes.title.text = title
        sub = self._ph(s, 1)
        if sub is not None:
            sub.text = subtitle
        return s

    def section(self, title: str):
        s = self._new("section")
        s.shapes.title.text = title
        return s

    def agenda(self, items, heading: str = "Contents"):
        s = self._new("contents")
        head = self._ph(s, 15)
        if head is not None:
            head.text = heading
        body = self._ph(s, 14)
        if body is not None:
            body.text_frame.clear()
            for i, it in enumerate(items):
                p = body.text_frame.paragraphs[0] if i == 0 else body.text_frame.add_paragraph()
                r1 = p.add_run(); r1.text = f"{i + 1:02d}   "
                self._style_run(r1, size=22, bold=True, color=ORANGE)
                r2 = p.add_run(); r2.text = it
                self._style_run(r2, size=22, color=NAVY)
                p.space_after = Pt(10)
        return s

    def bullets(self, title: str, items, size: int = 18):
        s = self._new("content")
        self._set_title(s, title)
        self._fill_bullets(self._ph(s, 1).text_frame, items, size=size)
        return s

    content = bullets

    def two_column(self, title, left, right, left_heading=None, right_heading=None, size=16):
        if left_heading or right_heading:
            s = self._new("comparison")
            self._set_title(s, title)
            for idx, txt in ((1, left_heading or ""), (3, right_heading or "")):
                ph = self._ph(s, idx)
                ph.text_frame.text = txt
                for r in ph.text_frame.paragraphs[0].runs:
                    self._style_run(r, size=18, bold=True, color=NAVY)
            self._fill_bullets(self._ph(s, 2).text_frame, left, size=size)
            self._fill_bullets(self._ph(s, 4).text_frame, right, size=size)
        else:
            s = self._new("two")
            self._set_title(s, title)
            self._fill_bullets(self._ph(s, 1).text_frame, left, size=size)
            self._fill_bullets(self._ph(s, 2).text_frame, right, size=size)
        return s

    def table(self, title, rows, col_widths=None, font_size=12, note=None):
        """rows[0] is the header row. Numbers (str starting with digit, $, -, +) are right-aligned."""
        s = self._new("title_only")
        self._set_title(s, title)
        nrows, ncols = len(rows), len(rows[0])
        x, y, w = CONTENT["x"], CONTENT["y"], CONTENT["w"]
        row_h = 0.4
        shape = s.shapes.add_table(nrows, ncols, Inches(x), Inches(y), Inches(w), Inches(row_h * nrows))
        tbl = shape.table
        tblPr = tbl._tbl.tblPr
        style = tblPr.find("{http://schemas.openxmlformats.org/drawingml/2006/main}tableStyleId")
        if style is not None:
            style.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # "No Style, Table Grid"
        if col_widths:
            for i, cw in enumerate(col_widths):
                tbl.columns[i].width = Inches(cw)
        for r_i, row in enumerate(rows):
            for c_i, val in enumerate(row):
                cell = tbl.cell(r_i, c_i)
                cell.margin_left = cell.margin_right = Inches(0.08)
                cell.vertical_anchor = MSO_ANCHOR.MIDDLE
                tf = cell.text_frame
                tf.text = ""
                p = tf.paragraphs[0]
                run = p.add_run(); run.text = str(val)
                txt = str(val).strip()
                is_num = r_i > 0 and txt[:1] in "0123456789$-+(" and c_i > 0
                p.alignment = PP_ALIGN.RIGHT if is_num else PP_ALIGN.LEFT
                cell.fill.solid()
                if r_i == 0:
                    cell.fill.fore_color.rgb = NAVY
                    self._style_run(run, size=font_size, bold=True, color=WHITE)
                else:
                    cell.fill.fore_color.rgb = SUBTLE if r_i % 2 == 0 else WHITE
                    self._style_run(run, size=font_size, color=TEXT)
        if note:
            self._textbox(s, x, y + row_h * nrows + 0.15, w, 0.4, note, size=10, color=MUTED)
        return s

    def kpis(self, title, items, note=None):
        """items: list of (value, label) - 2 to 4 tiles."""
        s = self._new("title_only")
        self._set_title(s, title)
        n = len(items)
        gap = 0.3
        x0, y0, w = CONTENT["x"], CONTENT["y"] + 0.3, CONTENT["w"]
        tw = (w - gap * (n - 1)) / n
        for i, (val, label) in enumerate(items):
            x = x0 + i * (tw + gap)
            box = s.shapes.add_shape(1, Inches(x), Inches(y0), Inches(tw), Inches(2.0))
            box.fill.solid(); box.fill.fore_color.rgb = WHITE
            box.line.color.rgb = LINE; box.line.width = Pt(1)
            box.shadow.inherit = False
            bar = s.shapes.add_shape(1, Inches(x), Inches(y0), Inches(tw), Inches(0.08))
            bar.fill.solid(); bar.fill.fore_color.rgb = ORANGE if i == 0 else NAVY
            bar.line.fill.background(); bar.shadow.inherit = False
            self._textbox(s, x + 0.2, y0 + 0.35, tw - 0.4, 0.9, val, size=36, bold=True, color=NAVY)
            self._textbox(s, x + 0.2, y0 + 1.25, tw - 0.4, 0.6, label, size=14, color=TEXT2)
        if note:
            self._textbox(s, x0, y0 + 2.4, w, 1.5, note, size=14, color=TEXT2)
        return s

    def image(self, title, path, caption=None):
        s = self._new("title_only")
        self._set_title(s, title)
        from PIL import Image  # pillow ships with python-pptx
        with Image.open(path) as im:
            iw, ih = im.size
        box_w, box_h = CONTENT["w"], CONTENT["h"] - (0.5 if caption else 0)
        scale = min(box_w / iw, box_h / ih)
        w, h = iw * scale, ih * scale
        x = CONTENT["x"] + (box_w - w) / 2
        s.shapes.add_picture(str(path), Inches(x), Inches(CONTENT["y"]), Inches(w), Inches(h))
        if caption:
            self._textbox(s, CONTENT["x"], CONTENT["y"] + h + 0.1, CONTENT["w"], 0.4, caption,
                          size=11, color=MUTED, align=PP_ALIGN.CENTER)
        return s

    def blank(self, title=None):
        s = self._new("title_only" if title else "blank")
        if title:
            self._set_title(s, title)
        return s

    def closing(self, text="Thank you", subtitle=""):
        s = self._new("title", footer=False)
        s.shapes.title.text = text
        sub = self._ph(s, 1)
        if sub is not None:
            sub.text = subtitle
        return s

    def notes(self, slide, text):
        slide.notes_slide.notes_text_frame.text = text

    def save(self, path):
        self.prs.save(str(path))
        return path


if __name__ == "__main__":
    import sys
    out = sys.argv[1] if len(sys.argv) > 1 else "ubee-sample.pptx"
    d = UbeeDeck()
    d.title_slide("Ubee Deck Title", "Presenter Name | Date")
    d.bullets("Slide title", ["First point", ("Supporting detail", 1), "Second point"])
    d.save(out)
    print("wrote", out)
