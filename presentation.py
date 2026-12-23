"""Erzeugt eine PowerPoint-Datei (.pptx) aus einer von der KI gelieferten Gliederung."""
import io
import json
import re

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Emu, Inches, Pt

THEMES = {
    "aurora": {"bg": "0B0B24", "card": "17173A", "text": "F4F4FF", "muted": "A9A9D0", "a": "8B5CF6", "b": "22D3EE"},
    "ozean": {"bg": "041A24", "card": "0A2C3C", "text": "E9F9FF", "muted": "8FB7C6", "a": "0EA5E9", "b": "14B8A6"},
    "sonne": {"bg": "FFF8EC", "card": "FFFFFF", "text": "2A1B05", "muted": "8A6B2E", "a": "F97316", "b": "F43F5E"},
    "graphit": {"bg": "101218", "card": "1B1E27", "text": "F2F3F7", "muted": "9A9EB0", "a": "3B82F6", "b": "6366F1"},
}


def parse(text: str) -> dict:
    s = text.strip()
    s = re.sub(r"^```(?:json)?|```$", "", s, flags=re.M).strip()
    i, j = s.find("{"), s.rfind("}")
    if i < 0 or j <= i:
        raise ValueError("kein JSON")
    data = json.loads(s[i:j + 1])
    if not isinstance(data.get("slides"), list) or not data["slides"]:
        raise ValueError("keine Folien")
    return data


def parse_any(text: str) -> dict:
    s = re.sub(r"^```(?:json)?|```$", "", text.strip(), flags=re.M).strip()
    i, j = s.find("{"), s.rfind("}")
    if i < 0 or j <= i:
        raise ValueError("kein JSON")
    return json.loads(s[i:j + 1])


def safe_name(title: str) -> str:
    n = re.sub(r"[^\w\- ]+", "", str(title), flags=re.UNICODE).strip().replace(" ", "-")
    return (n or "Praesentation")[:50]


def _rgb(h):
    return RGBColor.from_string(h)


def _clip(v, n):
    return " ".join(str(v or "").split())[:n]


def build(data: dict, n: int, theme: str) -> bytes:
    c = THEMES.get(theme, THEMES["aurora"])
    prs = Presentation()
    prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
    W, H = prs.slide_width, prs.slide_height
    blank = prs.slide_layouts[6]

    def bg(slide):
        slide.background.fill.solid()
        slide.background.fill.fore_color.rgb = _rgb(c["bg"])

    def rect(slide, x, y, w, h, color, shape=MSO_SHAPE.RECTANGLE):
        r = slide.shapes.add_shape(shape, x, y, w, h)
        r.fill.solid(); r.fill.fore_color.rgb = _rgb(color); r.line.fill.background()
        return r

    def text(slide, x, y, w, h, s, size, color, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
        tb = slide.shapes.add_textbox(x, y, w, h)
        tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
        p = tf.paragraphs[0]; p.alignment = align
        r = p.add_run(); r.text = s
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = _rgb(color); r.font.name = "Calibri"
        return tb

    # Titelfolie
    s = prs.slides.add_slide(blank); bg(s)
    rect(s, 0, 0, Inches(0.5), H, c["a"])
    rect(s, Inches(0.5), 0, Inches(0.18), H, c["b"])
    text(s, Inches(1.4), Inches(2.3), Inches(10.6), Inches(2.0), _clip(data.get("title"), 90), 46, c["text"], True, anchor=MSO_ANCHOR.BOTTOM)
    text(s, Inches(1.4), Inches(4.5), Inches(10.6), Inches(1.0), _clip(data.get("subtitle"), 140), 22, c["muted"])

    slides = data["slides"][:n]
    for idx, sl in enumerate(slides, start=1):
        s = prs.slides.add_slide(blank); bg(s)
        rect(s, 0, 0, W, Inches(0.12), c["a"])
        rect(s, Inches(0.9), Inches(0.62), Inches(0.12), Inches(0.9), c["b"])
        text(s, Inches(1.2), Inches(0.5), Inches(11.2), Inches(1.2), _clip(sl.get("title"), 80), 34, c["text"], True, anchor=MSO_ANCHOR.MIDDLE)
        rect(s, Inches(0.9), Inches(1.95), Inches(11.55), Inches(4.7), c["card"], MSO_SHAPE.ROUNDED_RECTANGLE).adjustments[0] = 0.04
        bullets = [_clip(b, 150) for b in (sl.get("bullets") or [])][:6]
        tb = s.shapes.add_textbox(Inches(1.4), Inches(2.3), Inches(10.6), Inches(4.0))
        tf = tb.text_frame; tf.word_wrap = True
        for i, b in enumerate(bullets):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.space_after = Pt(14)
            r1 = p.add_run(); r1.text = "●  "; r1.font.size = Pt(16); r1.font.color.rgb = _rgb(c["b"])
            r2 = p.add_run(); r2.text = b; r2.font.size = Pt(24); r2.font.color.rgb = _rgb(c["text"]); r2.font.name = "Calibri"
        text(s, Inches(11.6), Inches(6.9), Inches(1.4), Inches(0.4), str(idx), 14, c["muted"], align=PP_ALIGN.RIGHT)
        if sl.get("notes"):
            s.notes_slide.notes_text_frame.text = _clip(sl["notes"], 600)

    out = io.BytesIO()
    prs.save(out)
    return out.getvalue()
