/**
 * ubee-pptxgenjs.js - Ubee slide masters and helpers for pptxgenjs (Node).
 *
 *   npm install pptxgenjs
 *   const { createUbeeDeck } = require("./ubee-pptxgenjs");
 *   const deck = createUbeeDeck();                 // returns helpers around a pptxgenjs instance
 *   deck.titleSlide("Deck title", "Presenter | Date");
 *   deck.bullets("Slide title", ["Point", { text: "Sub point", level: 1 }]);
 *   await deck.save("out.pptx");
 *
 * Use this when you build decks from code in JavaScript. For the most faithful result
 * (real template layouts, editable placeholders), prefer scripts/ubee_pptx.py.
 * The background images already contain the Ubee logo: never add a second logo.
 */
const path = require("path");
const fs = require("fs");
const PptxGenJS = require("pptxgenjs");

const SKILL = path.resolve(__dirname, "..");
const TOK = JSON.parse(fs.readFileSync(path.join(SKILL, "tokens", "tokens.json"), "utf8"));
const hex = (g, k) => TOK.color[g][k].value.replace("#", "");

const C = {
  navy: hex("brand", "navy"), orange: hex("brand", "orange"), gold: hex("brand", "gold"),
  bullet: hex("brand", "bullet"), title: hex("text", "title"), text: hex("text", "body"),
  text2: hex("text", "secondary"), muted: hex("text", "muted"), subtle: hex("surface", "subtle"),
  line: hex("surface", "line"), white: "FFFFFF",
};
const FONT = TOK.font.body.value;         // "Open Sans"
const L = TOK.layout;                       // inches
const BG = (name) => path.join(SKILL, "assets", "backgrounds", name);
const FOOTER = (year) => TOK.text.footer.replace("{year}", String(year));

function createUbeeDeck({ year = new Date().getFullYear(), title = "Ubee presentation" } = {}) {
  const pptx = new PptxGenJS();
  pptx.layout = "LAYOUT_WIDE";              // 13.333 x 7.5 in
  pptx.title = title;
  pptx.company = "Ubee Interactive";
  pptx.theme = { headFontFace: FONT, bodyFontFace: FONT };

  const footerObjs = [
    { text: { text: FOOTER(year), options: { x: L.footer.x, y: L.footer.y, w: L.footer.w, h: L.footer.h,
      fontFace: FONT, fontSize: 9, color: C.muted, valign: "middle" } } },
  ];
  const slideNumber = { x: 12.55, y: L["page-number"].y + 0.08, w: 0.5, h: 0.25, fontFace: FONT,
    fontSize: 9, color: C.muted, align: "right" };

  pptx.defineSlideMaster({ title: "UBEE_TITLE", background: { path: BG("bg-title.jpg") } });
  pptx.defineSlideMaster({ title: "UBEE_SECTION", background: { path: BG("bg-section.jpg") },
    objects: footerObjs, slideNumber });
  pptx.defineSlideMaster({ title: "UBEE_CONTENT", background: { path: BG("bg-content.jpg") },
    objects: footerObjs, slideNumber });

  const titleText = (s, text) => s.addText(text, { x: L.title.x, y: L.title.y, w: L.title.w, h: L.title.h,
    fontFace: FONT, fontSize: 24, bold: true, color: C.title, valign: "middle", margin: 0.05 });

  const bulletRuns = (items, size = 18) => items.map((it) => {
    const o = typeof it === "string" ? { text: it, level: 0 } : it;
    const lvl = o.level || 0;
    return { text: o.text, options: { bullet: { characterCode: "2022", indent: 18 }, indentLevel: lvl,
      fontSize: size - 2 * lvl, color: lvl ? C.text2 : C.text, breakLine: true, paraSpaceAfter: 6 } };
  });

  const api = {
    pptx, colors: C, font: FONT, layout: L,

    titleSlide(title, subtitle = "") {
      const s = pptx.addSlide({ masterName: "UBEE_TITLE" });
      s.addText(title, { x: 1.98, y: 2.02, w: 7.02, h: 2.61, fontFace: FONT, fontSize: 44, color: C.title,
        align: "right", valign: "bottom" });
      if (subtitle) s.addText(subtitle, { x: 2.35, y: 4.8, w: 6.67, h: 0.8, fontFace: FONT, fontSize: 20,
        color: C.text, align: "right", valign: "top" });
      return s;
    },

    section(title) {
      const s = pptx.addSlide({ masterName: "UBEE_SECTION" });
      s.addText(title, { x: 0.9, y: 3.0, w: 11.5, h: 1.2, fontFace: FONT, fontSize: 36, color: C.title,
        align: "center", valign: "middle" });
      return s;
    },

    agenda(items, heading = "Contents") {
      const s = pptx.addSlide({ masterName: "UBEE_CONTENT" });
      s.addText(heading, { x: 2.65, y: 1.6, w: 8, h: 0.7, fontFace: FONT, fontSize: 36, bold: true, color: C.text });
      s.addText(items.map((t, i) => [
        { text: String(i + 1).padStart(2, "0") + "   ", options: { bold: true, color: C.orange } },
        { text: t, options: { color: C.navy, breakLine: true } },
      ]).flat(), { x: 2.65, y: 2.45, w: 9, h: 3.8, fontFace: FONT, fontSize: 22, valign: "top", paraSpaceAfter: 10 });
      return s;
    },

    bullets(title, items, { size = 18 } = {}) {
      const s = pptx.addSlide({ masterName: "UBEE_CONTENT" });
      titleText(s, title);
      s.addText(bulletRuns(items, size), { x: L.content.x, y: L.content.y, w: L.content.w, h: L.content.h,
        fontFace: FONT, valign: "top" });
      return s;
    },

    twoColumn(title, left, right, { leftHeading, rightHeading, size = 16 } = {}) {
      const s = pptx.addSlide({ masterName: "UBEE_CONTENT" });
      titleText(s, title);
      const colW = (L.content.w - 0.4) / 2;
      [[left, leftHeading, L.content.x], [right, rightHeading, L.content.x + colW + 0.4]].forEach(([items, head, x]) => {
        let y = L.content.y;
        if (head) {
          s.addText(head, { x, y, w: colW, h: 0.45, fontFace: FONT, fontSize: 18, bold: true, color: C.navy });
          s.addShape(pptx.ShapeType.line, { x, y: y + 0.5, w: colW, h: 0, line: { color: C.orange, width: 1.5 } });
          y += 0.65;
        }
        s.addText(bulletRuns(items, size), { x, y, w: colW, h: L.content.h - (y - L.content.y), fontFace: FONT, valign: "top" });
      });
      return s;
    },

    table(title, rows, { colW, fontSize = 12, note } = {}) {
      const s = pptx.addSlide({ masterName: "UBEE_CONTENT" });
      titleText(s, title);
      const isNum = (v) => /^[\d$+\-(]/.test(String(v).trim());
      const data = rows.map((r, ri) => r.map((v, ci) => ({
        text: String(v),
        options: ri === 0
          ? { bold: true, color: C.white, fill: { color: C.navy } }
          : { color: C.text, fill: { color: ri % 2 === 0 ? C.subtle : C.white }, align: ci > 0 && isNum(v) ? "right" : "left" },
      })));
      s.addTable(data, { x: L.content.x, y: L.content.y, w: L.content.w, colW, fontFace: FONT, fontSize,
        border: { type: "solid", pt: 0.75, color: C.line }, rowH: 0.4, valign: "middle", margin: 0.08 });
      if (note) s.addText(note, { x: L.content.x, y: L.content.y + 0.4 * rows.length + 0.15, w: L.content.w, h: 0.4,
        fontFace: FONT, fontSize: 10, color: C.muted });
      return s;
    },

    kpis(title, items, { note } = {}) {
      const s = pptx.addSlide({ masterName: "UBEE_CONTENT" });
      titleText(s, title);
      const gap = 0.3, n = items.length, tw = (L.content.w - gap * (n - 1)) / n, y = L.content.y + 0.3;
      items.forEach(([val, label], i) => {
        const x = L.content.x + i * (tw + gap);
        s.addShape(pptx.ShapeType.rect, { x, y, w: tw, h: 2.0, fill: { color: C.white }, line: { color: C.line, width: 1 } });
        s.addShape(pptx.ShapeType.rect, { x, y, w: tw, h: 0.08, fill: { color: i === 0 ? C.orange : C.navy }, line: { type: "none" } });
        s.addText(val, { x: x + 0.2, y: y + 0.35, w: tw - 0.4, h: 0.9, fontFace: FONT, fontSize: 36, bold: true, color: C.navy });
        s.addText(label, { x: x + 0.2, y: y + 1.25, w: tw - 0.4, h: 0.6, fontFace: FONT, fontSize: 14, color: C.text2 });
      });
      if (note) s.addText(note, { x: L.content.x, y: y + 2.4, w: L.content.w, h: 1.2, fontFace: FONT, fontSize: 14, color: C.text2, valign: "top" });
      return s;
    },

    image(title, imgPath, { caption } = {}) {
      const s = pptx.addSlide({ masterName: "UBEE_CONTENT" });
      titleText(s, title);
      s.addImage({ path: imgPath, x: L.content.x, y: L.content.y, w: L.content.w, h: L.content.h - (caption ? 0.5 : 0),
        sizing: { type: "contain", w: L.content.w, h: L.content.h - (caption ? 0.5 : 0) } });
      if (caption) s.addText(caption, { x: L.content.x, y: L.content.y + L.content.h - 0.45, w: L.content.w, h: 0.4,
        fontFace: FONT, fontSize: 11, color: C.muted, align: "center" });
      return s;
    },

    blank(title) {
      const s = pptx.addSlide({ masterName: "UBEE_CONTENT" });
      if (title) titleText(s, title);
      return s;
    },

    closing(text = "Thank you", subtitle = "") { return api.titleSlide(text, subtitle); },

    save(file) { return pptx.writeFile({ fileName: file }); },
  };
  return api;
}

module.exports = { createUbeeDeck, UBEE_COLORS: C, UBEE_FONT: FONT, UBEE_LAYOUT: L };
