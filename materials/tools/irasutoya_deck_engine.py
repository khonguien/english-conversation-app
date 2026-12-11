# -*- coding: utf-8 -*-
"""Shared Editorial Courseware v2 engine for Irasutoya 16:9 PPTX decks."""

import math
import os
import re
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
CACHE_DIR = os.path.join(SCRIPT_DIR, "cached_images", "irasutoya")

FONT_HEADING = "Segoe UI"
FONT_BODY = "Segoe UI"

COLOR_PRIMARY = RGBColor(30, 58, 138)          # #1E3A8A
COLOR_BLUE_ACCENT = RGBColor(37, 99, 235)      # #2563EB
COLOR_BLUE_HIGHLIGHT = RGBColor(29, 78, 216)   # #1D4ED8
COLOR_AMBER_ACCENT = RGBColor(217, 119, 6)     # #D97706
COLOR_NAVY_DARK = RGBColor(15, 23, 42)         # #0F172A
COLOR_CARD_BG = RGBColor(248, 250, 252)        # #F8FAFC
COLOR_CARD_BORDER = RGBColor(226, 232, 240)    # #E2E8F0
COLOR_TEXT_MUTED = RGBColor(100, 116, 139)     # #64748B
COLOR_VI_STAFF = RGBColor(37, 99, 235)         # #2563EB
COLOR_VI_CUSTOMER = RGBColor(180, 83, 9)       # #B45309
COLOR_WHITE = RGBColor(255, 255, 255)

COLOR_DARK_BG = RGBColor(15, 23, 42)           # #0F172A
COLOR_DARK_CARD = RGBColor(30, 41, 59)         # #1E293B
COLOR_NAVY_DEEP = RGBColor(23, 37, 84)         # #172554
COLOR_SKY_LIGHT = RGBColor(147, 197, 253)      # #93C5FD
COLOR_SKY_BORDER = RGBColor(56, 189, 248)      # #38BDF8
COLOR_SKY_LABEL = RGBColor(2, 132, 199)        # #0284C7
COLOR_AMBER_LIGHT = RGBColor(253, 230, 138)    # #FDE68A
COLOR_AMBER_BRIGHT = RGBColor(251, 191, 36)    # #FBBF24
COLOR_AMBER_SOLID = RGBColor(245, 158, 11)     # #F59E0B
COLOR_HALO_AI = RGBColor(219, 234, 254)        # #DBEAFE
COLOR_HALO_USER = RGBColor(254, 243, 199)      # #FEF3C7
COLOR_TEXT_DARK_SUB = RGBColor(203, 213, 225)  # #CBD5E1
COLOR_ROW_USER = RGBColor(255, 251, 235)       # #FFFBEB

BUBBLE_STAFF_BG = RGBColor(238, 246, 255)      # #EEF6FF
BUBBLE_STAFF_LINE = RGBColor(96, 165, 250)     # #60A5FA
BUBBLE_CUSTOMER_BG = RGBColor(254, 249, 238)   # #FEF9EE
BUBBLE_CUSTOMER_LINE = RGBColor(245, 158, 11)  # #F59E0B


def get_asset(filename_or_key):
    """Retrieve absolute path to cached Irasutoya PNG if valid."""
    if not filename_or_key:
        return None
    name = filename_or_key if filename_or_key.lower().endswith(".png") else f"{filename_or_key}.png"
    path = os.path.join(CACHE_DIR, name)
    if os.path.exists(path) and os.path.getsize(path) > 500:
        return path
    return None


def add_fitted_picture(slide, img_path, box_left, box_top, max_w, max_h, align_center=True):
    """Add an image scaled proportionally within max_w and max_h bounds."""
    if not img_path or not os.path.exists(img_path):
        return None
    try:
        with Image.open(img_path) as im:
            iw, ih = im.size
        scale = min(max_w / iw, max_h / ih)
        final_w = int(iw * scale)
        final_h = int(ih * scale)
        if align_center:
            final_left = int(box_left + (max_w - final_w) / 2)
            final_top = int(box_top + (max_h - final_h) / 2)
        else:
            final_left = int(box_left)
            final_top = int(box_top)
        return slide.shapes.add_picture(img_path, final_left, final_top, width=final_w, height=final_h)
    except Exception as exc:
        print(f"Error loading image {img_path}: {exc}")
        return None


def create_deck():
    """Create 16:9 widescreen presentation (13.333 x 7.5 inches)."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


def save_deck(prs, output_path, fallback_path=None):
    """Save presentation with Windows PowerPoint lock fallback."""
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    target_out = output_path
    try:
        prs.save(target_out)
        print(f"SUCCESS: Presentation saved at: {target_out}")
    except PermissionError:
        if fallback_path:
            print(f"WARNING: {target_out} is locked. Saving to fallback: {fallback_path}")
            prs.save(fallback_path)
            target_out = fallback_path
            print(f"SUCCESS: Saved to fallback at: {target_out}")
        else:
            raise
    print(f"Total slides generated: {len(prs.slides)}")
    return target_out


def set_slide_bg(slide, color_rgb):
    """Set solid background color on a slide."""
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color_rgb


def disable_shadow(shape):
    """Disable default Office drop shadow for crisp flat UI shapes."""
    shape.shadow.inherit = False


def add_highlighted_runs(paragraph, text, vocab_words, base_font, base_size, base_color, highlight_color, bold=True, italic=False):
    """Add text runs to a paragraph, highlighting target vocabulary words/phrases."""
    if not vocab_words:
        r = paragraph.add_run()
        r.text = text
        r.font.name = base_font
        r.font.size = Pt(base_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = base_color
        return

    patterns = []
    for w in sorted(set(vocab_words), key=len, reverse=True):
        w_clean = w.strip()
        if not w_clean:
            continue
        esc = re.escape(w_clean)
        if w_clean.endswith("e"):
            stem = re.escape(w_clean[:-1])
            patterns.append(rf"\b(?:{esc}(?:s|d)?|{stem}(?:ed|ing))\b")
        else:
            patterns.append(rf"\b{esc}(?:s|es|ed|ing)?\b")

    if not patterns:
        r = paragraph.add_run()
        r.text = text
        r.font.name = base_font
        r.font.size = Pt(base_size)
        r.font.bold = bold
        r.font.italic = italic
        r.font.color.rgb = base_color
        return

    regex = re.compile("(" + "|".join(patterns) + ")", re.IGNORECASE)
    for part in regex.split(text):
        if not part:
            continue
        r = paragraph.add_run()
        r.text = part
        r.font.name = base_font
        r.font.size = Pt(base_size)
        r.font.bold = bold
        r.font.italic = italic
        if regex.fullmatch(part):
            r.font.color.rgb = highlight_color
            r.font.underline = True
        else:
            r.font.color.rgb = base_color


def add_header(slide, title_text, category_badge="", subtitle_text="", title_size=22):
    """Standard aesthetic header banner for 16:9 slides."""
    header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.733), Inches(0.95))
    tf = header_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p = tf.paragraphs[0]
    if category_badge:
        run_badge = p.add_run()
        run_badge.text = f"[{category_badge}]  "
        run_badge.font.name = FONT_HEADING
        run_badge.font.size = Pt(14)
        run_badge.font.bold = True
        run_badge.font.color.rgb = COLOR_AMBER_ACCENT

    run_title = p.add_run()
    run_title.text = title_text
    run_title.font.name = FONT_HEADING
    run_title.font.size = Pt(title_size)
    run_title.font.bold = True
    run_title.font.color.rgb = COLOR_PRIMARY

    if subtitle_text:
        p_sub = tf.add_paragraph()
        p_sub.space_before = Pt(2)
        run_sub = p_sub.add_run()
        run_sub.text = subtitle_text
        run_sub.font.name = FONT_BODY
        run_sub.font.size = Pt(14)
        run_sub.font.color.rgb = COLOR_TEXT_MUTED


def add_cover_slide(prs, title_text, tag_text, deco_img_filename, primary_color=COLOR_PRIMARY):
    """Slide 1: Minimalist Cover Slide."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    left_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(0.8), Inches(5.0), Inches(5.9)
    )
    left_card.adjustments[0] = 0.03
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)

    deco_img = get_asset(deco_img_filename)
    if deco_img:
        add_fitted_picture(slide, deco_img, Inches(1.1), Inches(1.15), Inches(4.4), Inches(4.35), align_center=True)

    tag_box = slide.shapes.add_textbox(Inches(0.95), Inches(5.75), Inches(4.7), Inches(0.65))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.alignment = PP_ALIGN.CENTER
    r_tag = p_tag.add_run()
    r_tag.text = tag_text
    r_tag.font.name = FONT_BODY
    r_tag.font.size = Pt(14)
    r_tag.font.bold = True
    r_tag.font.color.rgb = COLOR_TEXT_MUTED

    right_box = slide.shapes.add_textbox(Inches(6.3), Inches(2.85), Inches(6.2), Inches(1.8))
    tf = right_box.text_frame
    tf.word_wrap = True
    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    r1 = p1.add_run()
    r1.text = title_text
    r1.font.name = FONT_HEADING
    r1.font.size = Pt(36)
    r1.font.bold = True
    r1.font.color.rgb = primary_color


def add_hero_vocab_slide(prs, index, total, vocab_data, img_filename, fallback_category_vi="Từ vựng trọng tâm"):
    """Hero Card Vocabulary Slide (1 word per slide)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.35), Inches(11.733), Inches(0.95))
    tf_hdr = header_box.text_frame
    tf_hdr.word_wrap = True
    tf_hdr.margin_left = tf_hdr.margin_top = tf_hdr.margin_right = tf_hdr.margin_bottom = 0

    p_badge = tf_hdr.paragraphs[0]
    r_badge = p_badge.add_run()
    r_badge.text = f"[VOCABULARY ({index:02d}/{total:02d})]"
    r_badge.font.name = FONT_HEADING
    r_badge.font.size = Pt(14)
    r_badge.font.bold = True
    r_badge.font.color.rgb = COLOR_AMBER_ACCENT

    p_sub = tf_hdr.add_paragraph()
    p_sub.space_before = Pt(2)
    r_sub = p_sub.add_run()
    r_sub.text = vocab_data.get("category_vi", fallback_category_vi)
    r_sub.font.name = FONT_BODY
    r_sub.font.size = Pt(14)
    r_sub.font.color.rgb = COLOR_TEXT_MUTED

    left_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.45), Inches(4.8), Inches(5.45)
    )
    left_card.adjustments[0] = 0.04
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)

    img_path = get_asset(img_filename)
    if img_path:
        add_fitted_picture(slide, img_path, Inches(1.1), Inches(1.75), Inches(4.2), Inches(4.85), align_center=True)

    right_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.9), Inches(1.45), Inches(6.633), Inches(5.45)
    )
    right_card.adjustments[0] = 0.04
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = COLOR_WHITE
    right_card.line.color.rgb = COLOR_CARD_BORDER
    right_card.line.width = Pt(1.5)

    tf = right_card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.45)
    tf.margin_top = Inches(0.42)
    tf.margin_bottom = Inches(0.35)

    p_word = tf.paragraphs[0]
    r_word = p_word.add_run()
    r_word.text = vocab_data["word"]
    r_word.font.name = FONT_HEADING
    r_word.font.size = Pt(28)
    r_word.font.bold = True
    r_word.font.color.rgb = COLOR_PRIMARY

    p_meta = tf.add_paragraph()
    p_meta.space_before = Pt(4)
    r_pos = p_meta.add_run()
    r_pos.text = f"[{vocab_data.get('partOfSpeech', 'n')}]  "
    r_pos.font.name = FONT_HEADING
    r_pos.font.size = Pt(14)
    r_pos.font.bold = True
    r_pos.font.color.rgb = COLOR_AMBER_ACCENT

    r_ipa = p_meta.add_run()
    r_ipa.text = vocab_data.get("ipa", "")
    r_ipa.font.name = FONT_BODY
    r_ipa.font.size = Pt(14)
    r_ipa.font.color.rgb = COLOR_TEXT_MUTED

    p_m = tf.add_paragraph()
    p_m.space_before = Pt(14)
    r_m_val = p_m.add_run()
    r_m_val.text = f"Meaning: {vocab_data['meaningVi']}"
    r_m_val.font.name = FONT_BODY
    r_m_val.font.size = Pt(16)
    r_m_val.font.bold = True
    r_m_val.font.color.rgb = COLOR_NAVY_DARK

    if vocab_data.get("collocations"):
        p_ch = tf.add_paragraph()
        p_ch.space_before = Pt(16)
        r_ch = p_ch.add_run()
        r_ch.text = "COLLOCATIONS:"
        r_ch.font.name = FONT_HEADING
        r_ch.font.size = Pt(14)
        r_ch.font.bold = True
        r_ch.font.color.rgb = COLOR_PRIMARY

        for col in vocab_data["collocations"][:2]:
            p_c = tf.add_paragraph()
            p_c.space_before = Pt(4)
            r_c = p_c.add_run()
            r_c.text = f"• {col}"
            r_c.font.name = FONT_BODY
            r_c.font.size = Pt(14)
            r_c.font.color.rgb = COLOR_NAVY_DARK

    p_eh = tf.add_paragraph()
    p_eh.space_before = Pt(16)
    r_eh = p_eh.add_run()
    r_eh.text = "EXAMPLE:"
    r_eh.font.name = FONT_HEADING
    r_eh.font.size = Pt(14)
    r_eh.font.bold = True
    r_eh.font.color.rgb = COLOR_PRIMARY

    p_en = tf.add_paragraph()
    p_en.space_before = Pt(4)
    r_en = p_en.add_run()
    r_en.text = f"\"{vocab_data['exampleEn']}\""
    r_en.font.name = FONT_BODY
    r_en.font.size = Pt(14)
    r_en.font.bold = True
    r_en.font.color.rgb = COLOR_NAVY_DARK

    p_vi = tf.add_paragraph()
    p_vi.space_before = Pt(3)
    r_vi = p_vi.add_run()
    r_vi.text = f"({vocab_data['exampleVi']})"
    r_vi.font.name = FONT_BODY
    r_vi.font.size = Pt(14)
    r_vi.font.italic = True
    r_vi.font.color.rgb = COLOR_TEXT_MUTED


def add_scene_header(slide, badge_text, title_text, subtitle_text, scene_num, total_scenes, dark_mode=False):
    """Header with pill badge, title, situation, and top-right scene progress bar."""
    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.65), Inches(0.32), Inches(3.35), Inches(0.34))
    disable_shadow(pill)
    pill.adjustments[0] = 0.5
    pill.fill.solid()
    pill.fill.fore_color.rgb = COLOR_AMBER_SOLID if dark_mode else COLOR_PRIMARY
    pill.line.fill.background()

    tf_p = pill.text_frame
    tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_p.margin_left = tf_p.margin_right = Inches(0.10)
    tf_p.margin_top = tf_p.margin_bottom = 0
    p_b = tf_p.paragraphs[0]
    p_b.alignment = PP_ALIGN.CENTER
    r_b = p_b.add_run()
    r_b.text = badge_text
    r_b.font.name = FONT_HEADING
    r_b.font.size = Pt(12)
    r_b.font.bold = True
    r_b.font.color.rgb = COLOR_NAVY_DARK if dark_mode else COLOR_WHITE

    bar_total_w = Inches(2.15)
    bar_start_x = Inches(12.68) - bar_total_w
    seg_gap = Inches(0.06)
    seg_w = (bar_total_w - seg_gap * (total_scenes - 1)) / total_scenes
    for idx in range(1, total_scenes + 1):
        seg_x = bar_start_x + (idx - 1) * (seg_w + seg_gap)
        seg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, seg_x, Inches(0.42), seg_w, Inches(0.12))
        disable_shadow(seg)
        seg.adjustments[0] = 0.5
        seg.fill.solid()
        seg.line.fill.background()
        if idx == scene_num:
            seg.fill.fore_color.rgb = COLOR_AMBER_BRIGHT if dark_mode else COLOR_AMBER_ACCENT
        elif idx < scene_num:
            seg.fill.fore_color.rgb = COLOR_SKY_BORDER if dark_mode else COLOR_BLUE_ACCENT
        else:
            seg.fill.fore_color.rgb = COLOR_DARK_CARD if dark_mode else COLOR_CARD_BORDER

    txt_box = slide.shapes.add_textbox(Inches(4.15), Inches(0.28), Inches(6.20), Inches(0.48))
    tf_t = txt_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    p_t = tf_t.paragraphs[0]
    r_t = p_t.add_run()
    r_t.text = title_text
    r_t.font.name = FONT_HEADING
    t_sz = 15 if len(title_text) > 60 else (16 if len(title_text) > 46 else (18 if len(title_text) > 38 else 20))
    r_t.font.size = Pt(t_sz)
    r_t.font.bold = True
    r_t.font.color.rgb = COLOR_WHITE if dark_mode else COLOR_PRIMARY

    sub_box = slide.shapes.add_textbox(Inches(0.65), Inches(0.76), Inches(12.03), Inches(0.45))
    tf_s = sub_box.text_frame
    tf_s.word_wrap = True
    tf_s.margin_left = tf_s.margin_top = tf_s.margin_right = tf_s.margin_bottom = 0
    p_s = tf_s.paragraphs[0]
    r_s = p_s.add_run()
    r_s.text = subtitle_text
    r_s.font.name = FONT_BODY
    r_s.font.size = Pt(14)
    r_s.font.color.rgb = COLOR_TEXT_DARK_SUB if dark_mode else COLOR_TEXT_MUTED


def add_avatar_with_halo(slide, img_path, role_label, left, top, is_ai, dark_mode=False, halo_d_in=1.45):
    """Draw circular pastel halo behind avatar + compact role nameplate below."""
    halo_d = Inches(halo_d_in)
    halo_left = left + (Inches(1.70) - halo_d) / 2
    halo = slide.shapes.add_shape(MSO_SHAPE.OVAL, halo_left, top, halo_d, halo_d)
    disable_shadow(halo)
    halo.fill.solid()
    halo.fill.fore_color.rgb = COLOR_HALO_AI if is_ai else COLOR_HALO_USER
    halo.line.color.rgb = BUBBLE_STAFF_LINE if is_ai else BUBBLE_CUSTOMER_LINE
    halo.line.width = Pt(1.75)

    if img_path:
        pad = Inches(0.10)
        add_fitted_picture(slide, img_path, halo_left + pad, top + pad, halo_d - 2 * pad, halo_d - 2 * pad, align_center=True)

    plate_label = role_label.split("/")[0].strip()
    if len(plate_label) > 18:
        plate_label = plate_label.replace("Assistant", "Asst.")
    plate_h = Inches(0.28 if halo_d_in < 1.3 else 0.34)
    plate = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left - Inches(0.08), top + halo_d + Inches(0.06), Inches(1.86), plate_h)
    disable_shadow(plate)
    plate.adjustments[0] = 0.5
    plate.fill.solid()
    if dark_mode:
        plate.fill.fore_color.rgb = COLOR_DARK_CARD
        plate.line.color.rgb = COLOR_SKY_BORDER if is_ai else COLOR_AMBER_SOLID
    else:
        plate.fill.fore_color.rgb = COLOR_WHITE
        plate.line.color.rgb = BUBBLE_STAFF_LINE if is_ai else BUBBLE_CUSTOMER_LINE
    plate.line.width = Pt(1.25)

    tf_n = plate.text_frame
    tf_n.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf_n.margin_left = tf_n.margin_right = Inches(0.06)
    tf_n.margin_top = tf_n.margin_bottom = 0
    p_n = tf_n.paragraphs[0]
    p_n.alignment = PP_ALIGN.CENTER
    r_n = p_n.add_run()
    r_n.text = plate_label
    r_n.font.name = FONT_HEADING
    r_n.font.size = Pt(11 if len(plate_label) > 15 else 12)
    r_n.font.bold = True
    if dark_mode:
        r_n.font.color.rgb = COLOR_SKY_LIGHT if is_ai else COLOR_AMBER_LIGHT
    else:
        r_n.font.color.rgb = COLOR_PRIMARY if is_ai else COLOR_VI_CUSTOMER


def add_scenario_divider_slide(prs, scenario_data, scenario_num, left_char_info, right_char_info, tag_suffix="ENGLISH"):
    """High-contrast Deep Navy section cover slide before each scenario."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLOR_PRIMARY)

    bar = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(0.18), Inches(7.5))
    disable_shadow(bar)
    bar.fill.solid()
    bar.fill.fore_color.rgb = COLOR_AMBER_SOLID
    bar.line.fill.background()

    pill = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(0.75), Inches(3.3), Inches(0.42))
    disable_shadow(pill)
    pill.adjustments[0] = 0.5
    pill.fill.solid()
    pill.fill.fore_color.rgb = COLOR_AMBER_SOLID
    pill.line.fill.background()
    tf_p = pill.text_frame
    tf_p.vertical_anchor = MSO_ANCHOR.MIDDLE
    p_p = tf_p.paragraphs[0]
    p_p.alignment = PP_ALIGN.CENTER
    r_p = p_p.add_run()
    r_p.text = f"SCENARIO {scenario_num}  •  {tag_suffix}"
    r_p.font.name = FONT_HEADING
    r_p.font.size = Pt(13)
    r_p.font.bold = True
    r_p.font.color.rgb = COLOR_NAVY_DARK

    title_box = slide.shapes.add_textbox(Inches(0.75), Inches(1.32), Inches(7.2), Inches(3.10))
    tf = title_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0

    p_en = tf.paragraphs[0]
    r_en = p_en.add_run()
    r_en.text = scenario_data["titleEn"]
    r_en.font.name = FONT_HEADING
    r_en.font.size = Pt(25 if len(scenario_data["titleEn"]) > 45 or len(scenario_data["situation"]) > 130 else 30)
    r_en.font.bold = True
    r_en.font.color.rgb = COLOR_WHITE

    p_vi = tf.add_paragraph()
    p_vi.space_before = Pt(8)
    r_vi = p_vi.add_run()
    r_vi.text = scenario_data["titleVi"]
    r_vi.font.name = FONT_HEADING
    r_vi.font.size = Pt(17)
    r_vi.font.bold = True
    r_vi.font.color.rgb = COLOR_AMBER_LIGHT

    p_sit = tf.add_paragraph()
    p_sit.space_before = Pt(12)
    r_sit = p_sit.add_run()
    r_sit.text = scenario_data["situation"]
    r_sit.font.name = FONT_BODY
    r_sit.font.size = Pt(14)
    r_sit.font.color.rgb = COLOR_TEXT_DARK_SUB

    lbl_box = slide.shapes.add_textbox(Inches(0.75), Inches(4.50), Inches(7.2), Inches(0.32))
    r_lbl = lbl_box.text_frame.paragraphs[0].add_run()
    r_lbl.text = "KEY VOCABULARY IN THIS SCENARIO:"
    r_lbl.font.name = FONT_HEADING
    r_lbl.font.size = Pt(12)
    r_lbl.font.bold = True
    r_lbl.font.color.rgb = COLOR_SKY_LIGHT

    cur_x = Inches(0.75)
    cur_y = Inches(4.90)
    max_x = Inches(7.85)
    for v in scenario_data.get("vocabulary", []):
        word = v["word"]
        pw = Inches(max(1.25, 0.38 + len(word) * 0.115))
        if cur_x + pw > max_x:
            cur_x = Inches(0.75)
            cur_y += Inches(0.48)
        if cur_y > Inches(6.65):
            break
        vp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, cur_x, cur_y, pw, Inches(0.38))
        disable_shadow(vp)
        vp.adjustments[0] = 0.5
        vp.fill.solid()
        vp.fill.fore_color.rgb = COLOR_NAVY_DEEP
        vp.line.color.rgb = COLOR_SKY_BORDER
        vp.line.width = Pt(1.0)
        tf_v = vp.text_frame
        tf_v.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf_v.margin_left = tf_v.margin_right = Inches(0.06)
        p_v = tf_v.paragraphs[0]
        p_v.alignment = PP_ALIGN.CENTER
        r_v = p_v.add_run()
        r_v.text = word
        r_v.font.name = FONT_BODY
        r_v.font.size = Pt(13)
        r_v.font.bold = True
        r_v.font.color.rgb = COLOR_WHITE
        cur_x += pw + Inches(0.12)

    char_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(8.35), Inches(0.95), Inches(4.30), Inches(5.60))
    disable_shadow(char_card)
    char_card.adjustments[0] = 0.04
    char_card.fill.solid()
    char_card.fill.fore_color.rgb = COLOR_NAVY_DEEP
    char_card.line.color.rgb = COLOR_BLUE_ACCENT
    char_card.line.width = Pt(1.5)

    hdr_c = slide.shapes.add_textbox(Inches(8.55), Inches(1.18), Inches(3.90), Inches(0.35))
    p_hc = hdr_c.text_frame.paragraphs[0]
    p_hc.alignment = PP_ALIGN.CENTER
    r_hc = p_hc.add_run()
    r_hc.text = "CHARACTERS IN THIS SCENE"
    r_hc.font.name = FONT_HEADING
    r_hc.font.size = Pt(13)
    r_hc.font.bold = True
    r_hc.font.color.rgb = COLOR_SKY_LIGHT

    roles = scenario_data.get("defaultRoles", {})
    ai_role = roles.get("ai", {})
    user_role = roles.get("user", {})

    for c_info, r_data, is_ai, cy in [
        (left_char_info, ai_role, True, Inches(1.80)),
        (right_char_info, user_role, False, Inches(4.15)),
    ]:
        halo = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(8.65), cy, Inches(1.30), Inches(1.30))
        disable_shadow(halo)
        halo.fill.solid()
        halo.fill.fore_color.rgb = COLOR_HALO_AI if is_ai else COLOR_HALO_USER
        halo.line.color.rgb = COLOR_SKY_BORDER if is_ai else COLOR_AMBER_SOLID
        halo.line.width = Pt(1.75)
        img_p = get_asset(c_info["img"])
        if img_p:
            add_fitted_picture(slide, img_p, Inches(8.77), cy + Inches(0.12), Inches(1.06), Inches(1.06), align_center=True)

        info_b = slide.shapes.add_textbox(Inches(10.12), cy + Inches(0.15), Inches(2.35), Inches(1.10))
        tf_i = info_b.text_frame
        tf_i.word_wrap = True
        p_r1 = tf_i.paragraphs[0]
        r_r1 = p_r1.add_run()
        r_r1.text = r_data.get("name", c_info["role"])
        r_r1.font.name = FONT_HEADING
        r_r1.font.size = Pt(16)
        r_r1.font.bold = True
        r_r1.font.color.rgb = COLOR_WHITE if is_ai else COLOR_AMBER_LIGHT

        p_r2 = tf_i.add_paragraph()
        p_r2.space_before = Pt(4)
        r_r2 = p_r2.add_run()
        r_r2.text = r_data.get("titleVi", "")
        r_r2.font.name = FONT_BODY
        r_r2.font.size = Pt(14)
        r_r2.font.color.rgb = COLOR_TEXT_DARK_SUB


def add_character_scene_slide(prs, scene_meta, left_char_info, right_char_info, dialogue_turns, vocab_words=None, reflex_mode=False):
    """Editorial Courseware dialogue slide supporting 1-3 turns and long utterances."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLOR_DARK_BG if reflex_mode else COLOR_CARD_BG)

    if reflex_mode:
        badge = f"⚡ PHẢN XẠ {scene_meta['scenario_num']} • CẢNH {scene_meta['scene_num']}/{scene_meta['total_scenes']}"
    else:
        badge = f"HỘI THOẠI {scene_meta['scenario_num']} • CẢNH {scene_meta['scene_num']}/{scene_meta['total_scenes']}"

    add_scene_header(
        slide, badge, scene_meta["title"], scene_meta["situation"],
        scene_meta["scene_num"], scene_meta["total_scenes"], dark_mode=reflex_mode,
    )

    n = len(dialogue_turns)
    halo_d = 1.45
    if n == 1:
        top_positions = [Inches(2.45)]
        bubble_heights = [Inches(2.40)]
        en_size = 17
    elif n == 2:
        l0 = len(dialogue_turns[0]["textEn"]) + len(dialogue_turns[0]["textVi"])
        l1 = len(dialogue_turns[1]["textEn"]) + len(dialogue_turns[1]["textVi"])
        if max(len(dialogue_turns[0]["textEn"]), len(dialogue_turns[1]["textEn"])) <= 190:
            top_positions = [Inches(1.62), Inches(4.32)]
            bubble_heights = [Inches(2.05), Inches(2.05)]
            en_size = 17
        else:
            total_h = 5.20
            gap = 0.26
            avail = total_h - gap
            w0 = max(120, l0)
            w1 = max(120, l1)
            h0 = max(1.75, min(3.30, avail * (w0 / (w0 + w1))))
            h1 = avail - h0
            top_positions = [Inches(1.42), Inches(1.42 + h0 + gap)]
            bubble_heights = [Inches(h0), Inches(h1)]
            en_size = 15
    else:
        top_positions = [Inches(1.32), Inches(3.30), Inches(5.28)]
        bubble_heights = [Inches(1.78), Inches(1.78), Inches(1.78)]
        halo_d = 1.18
        en_size = 15

    bubble_w = Inches(9.88)

    for i, turn in enumerate(dialogue_turns[:3]):
        top_pos = top_positions[i]
        bubble_h = bubble_heights[i]
        is_staff = turn["speaker"] == "ai"
        role_name = turn["roleName"]
        av_top = top_pos + (bubble_h - Inches(halo_d + 0.35)) / 2

        if is_staff:
            avatar_path = get_asset(left_char_info["img"])
            add_avatar_with_halo(slide, avatar_path, role_name, Inches(0.65), av_top, is_ai=True, dark_mode=reflex_mode, halo_d_in=halo_d)

            bubble_left = Inches(2.80)
            bubble = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, bubble_left, top_pos, bubble_w, bubble_h)
            disable_shadow(bubble)
            bubble.fill.solid()
            bubble.fill.fore_color.rgb = COLOR_WHITE if reflex_mode else BUBBLE_STAFF_BG
            bubble.line.color.rgb = COLOR_SKY_BORDER if reflex_mode else BUBBLE_STAFF_LINE
            bubble.line.width = Pt(1.75)
            bubble.adjustments[0] = -0.535
            bubble.adjustments[1] = -0.10
            bubble.adjustments[2] = 0.08

            prefix = f"🔊 LISTEN  •  {role_name}" if reflex_mode else role_name
            prefix_col = COLOR_SKY_LABEL if reflex_mode else COLOR_PRIMARY
        else:
            bubble_left = Inches(0.65)
            bubble = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, bubble_left, top_pos, bubble_w, bubble_h)
            disable_shadow(bubble)
            bubble.fill.solid()
            if reflex_mode:
                bubble.fill.fore_color.rgb = COLOR_DARK_CARD
                bubble.line.color.rgb = COLOR_AMBER_SOLID
                bubble.line.width = Pt(2.25)
                bubble.line.dash_style = MSO_LINE_DASH_STYLE.DASH
            else:
                bubble.fill.fore_color.rgb = BUBBLE_CUSTOMER_BG
                bubble.line.color.rgb = BUBBLE_CUSTOMER_LINE
                bubble.line.width = Pt(1.75)
            bubble.adjustments[0] = 0.535
            bubble.adjustments[1] = -0.10
            bubble.adjustments[2] = 0.08

            avatar_path = get_asset(right_char_info["img"])
            add_avatar_with_halo(slide, avatar_path, role_name, Inches(10.98), av_top, is_ai=False, dark_mode=reflex_mode, halo_d_in=halo_d)

            prefix = "🎤 YOUR TURN — SPEAK IN ENGLISH" if reflex_mode else role_name
            prefix_col = COLOR_AMBER_BRIGHT if reflex_mode else COLOR_AMBER_ACCENT

        tf = bubble.text_frame
        tf.word_wrap = True
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf.margin_left = tf.margin_right = Inches(0.30)
        tf.margin_top = Inches(0.10)
        tf.margin_bottom = Inches(0.10)

        p_spk = tf.paragraphs[0]
        p_spk.alignment = PP_ALIGN.LEFT
        r_spk = p_spk.add_run()
        r_spk.text = prefix
        r_spk.font.name = FONT_HEADING
        r_spk.font.size = Pt(13)
        r_spk.font.bold = True
        r_spk.font.color.rgb = prefix_col

        if not reflex_mode or is_staff:
            p_en = tf.add_paragraph()
            p_en.space_before = Pt(4)
            hl_col = COLOR_BLUE_HIGHLIGHT if is_staff else COLOR_VI_CUSTOMER
            add_highlighted_runs(
                p_en, turn["textEn"], vocab_words,
                FONT_BODY, en_size, COLOR_NAVY_DARK, hl_col, bold=True, italic=False,
            )

        if not reflex_mode or not is_staff:
            p_vi = tf.add_paragraph()
            p_vi.space_before = Pt(4)
            r_vi = p_vi.add_run()
            r_vi.text = f"↳ {turn['textVi']}"
            r_vi.font.name = FONT_BODY
            if reflex_mode:
                vi_sz = 14 if (n >= 3 or len(turn["textVi"]) > 190) else 16
                r_vi.font.size = Pt(vi_sz)
                r_vi.font.bold = True
                r_vi.font.italic = True
                r_vi.font.color.rgb = COLOR_AMBER_LIGHT
            else:
                r_vi.font.size = Pt(14)
                r_vi.font.italic = True
                r_vi.font.color.rgb = COLOR_VI_STAFF if is_staff else COLOR_VI_CUSTOMER


def _render_full_script_page(prs, scenario_data, scenario_num, left_char_info, right_char_info, turns_subset, start_idx, vocab_words, is_vietnamese, part_label="", single_col=False):
    """Internal helper to render one Full Script page (2-col standard or 1-col for very long turns)."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, COLOR_CARD_BG)

    roles = scenario_data.get("defaultRoles", {})
    ai_vi = roles.get("ai", {}).get("titleVi", "Nhân viên").split("(")[0].strip()
    user_vi = roles.get("user", {}).get("titleVi", "Khách hàng").replace("(Bạn)", "").strip()

    if not is_vietnamese:
        badge = f"HỘI THOẠI {scenario_num} • FULL SCRIPT (EN){part_label}"
        title = f"FULL SCRIPT — {scenario_data['titleEn'].upper()}"
        subtitle = "Luyện đọc liền mạch, phát âm ngữ điệu (Shadowing & Fluency Practice)"
    else:
        badge = f"HỘI THOẠI {scenario_num} • BẢN DỊCH TIẾNG VIỆT{part_label}"
        title = f"BẢN DỊCH — {scenario_data['titleVi'].upper()}"
        subtitle = "Đối chiếu ngữ nghĩa tự nhiên, cách dùng từ và phản xạ thực tế"

    hdr = slide.shapes.add_textbox(Inches(0.65), Inches(0.28), Inches(7.95), Inches(0.95))
    tf_h = hdr.text_frame
    tf_h.word_wrap = True
    tf_h.margin_left = tf_h.margin_top = tf_h.margin_right = tf_h.margin_bottom = 0
    p_h = tf_h.paragraphs[0]
    r_b = p_h.add_run()
    r_b.text = f"[{badge}]  "
    r_b.font.name = FONT_HEADING
    r_b.font.size = Pt(13)
    r_b.font.bold = True
    r_b.font.color.rgb = COLOR_AMBER_ACCENT

    r_t = p_h.add_run()
    r_t.text = title
    r_t.font.name = FONT_HEADING
    r_t.font.size = Pt(16 if len(title) > 55 else 17)
    r_t.font.bold = True
    r_t.font.color.rgb = COLOR_PRIMARY

    p_sub = tf_h.add_paragraph()
    p_sub.space_before = Pt(3)
    r_s = p_sub.add_run()
    r_s.text = subtitle
    r_s.font.name = FONT_BODY
    r_s.font.size = Pt(14)
    r_s.font.color.rgb = COLOR_TEXT_MUTED

    for c_info, is_ai, lx in [
        (left_char_info, True, Inches(8.85)),
        (right_char_info, False, Inches(10.85)),
    ]:
        mini_h = slide.shapes.add_shape(MSO_SHAPE.OVAL, lx, Inches(0.34), Inches(0.52), Inches(0.52))
        disable_shadow(mini_h)
        mini_h.fill.solid()
        mini_h.fill.fore_color.rgb = COLOR_HALO_AI if is_ai else COLOR_HALO_USER
        mini_h.line.color.rgb = BUBBLE_STAFF_LINE if is_ai else BUBBLE_CUSTOMER_LINE
        mini_h.line.width = Pt(1.25)
        img_p = get_asset(c_info["img"])
        if img_p:
            add_fitted_picture(slide, img_p, lx + Inches(0.05), Inches(0.39), Inches(0.42), Inches(0.42), align_center=True)

        lb = slide.shapes.add_textbox(lx + Inches(0.58), Inches(0.42), Inches(1.38), Inches(0.38))
        tf_lb = lb.text_frame
        tf_lb.word_wrap = False
        p_lb = tf_lb.paragraphs[0]
        r_lb = p_lb.add_run()
        role_short = c_info["role"].split("/")[0].strip()
        r_lb.text = role_short
        r_lb.font.name = FONT_HEADING
        r_lb.font.size = Pt(11 if len(role_short) > 13 else 12)
        r_lb.font.bold = True
        r_lb.font.color.rgb = COLOR_PRIMARY if is_ai else COLOR_AMBER_ACCENT

    start_y = 1.42
    total_h = 5.65
    row_gap = 0.09

    if single_col:
        columns = [(Inches(0.65), Inches(12.03), turns_subset, start_idx)]
    else:
        mid = (len(turns_subset) + 1) // 2
        columns = [
            (Inches(0.65), Inches(5.85), turns_subset[:mid], start_idx),
            (Inches(6.83), Inches(5.85), turns_subset[mid:], start_idx + mid),
        ]

    for rx, col_w, col_turns, col_start in columns:
        if not col_turns:
            continue
        chars_per_line = 92 if single_col else 42
        weights = []
        for idx_t, t in enumerate(col_turns):
            txt = t["textVi"] if is_vietnamese else t["textEn"]
            spk = t["roleName"] if not is_vietnamese else (ai_vi if t["speaker"] == "ai" else user_vi)
            weights.append(max(2, math.ceil((len(spk) + len(txt) + 6) / chars_per_line)))
        avail_h = total_h - row_gap * (len(col_turns) - 1)
        sum_w = sum(weights)

        cur_y = start_y
        for idx_t, t in enumerate(col_turns):
            rh = avail_h * (weights[idx_t] / sum_w)
            ry = Inches(cur_y)
            row_h = Inches(rh)
            is_staff = t["speaker"] == "ai"

            card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, rx, ry, col_w, row_h)
            disable_shadow(card)
            card.adjustments[0] = 0.06
            card.fill.solid()
            card.fill.fore_color.rgb = COLOR_WHITE if is_staff else COLOR_ROW_USER
            card.line.color.rgb = COLOR_CARD_BORDER
            card.line.width = Pt(1.0)

            accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, rx, ry + Inches(0.08), Inches(0.07), row_h - Inches(0.16))
            disable_shadow(accent)
            accent.fill.solid()
            accent.fill.fore_color.rgb = COLOR_BLUE_ACCENT if is_staff else COLOR_AMBER_SOLID
            accent.line.fill.background()

            tf = card.text_frame
            tf.word_wrap = True
            tf.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf.margin_left = Inches(0.20)
            tf.margin_right = Inches(0.14)
            tf.margin_top = Inches(0.04)
            tf.margin_bottom = Inches(0.04)

            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.LEFT
            p.line_spacing = 1.05

            r_spk = p.add_run()
            spk_label = t["roleName"] if not is_vietnamese else (ai_vi if is_staff else user_vi)
            r_spk.text = f"{col_start + idx_t + 1:02d} • {spk_label}: "
            r_spk.font.name = FONT_HEADING
            r_spk.font.size = Pt(14)
            r_spk.font.bold = True
            r_spk.font.color.rgb = COLOR_PRIMARY if is_staff else COLOR_VI_CUSTOMER

            if not is_vietnamese:
                hl_col = COLOR_BLUE_HIGHLIGHT if is_staff else COLOR_VI_CUSTOMER
                add_highlighted_runs(
                    p, t["textEn"], vocab_words,
                    FONT_BODY, 14, COLOR_NAVY_DARK, hl_col, bold=False, italic=False,
                )
            else:
                r_txt = p.add_run()
                r_txt.text = t["textVi"]
                r_txt.font.name = FONT_BODY
                r_txt.font.size = Pt(14)
                r_txt.font.italic = True
                r_txt.font.color.rgb = COLOR_NAVY_DARK

            cur_y += rh + row_gap


def add_full_script_slide(prs, scenario_data, scenario_num, left_char_info, right_char_info, vocab_words=None, is_vietnamese=False):
    """Creates 2-column (or auto-split 1-column for >230 char turns) Full Script slides."""
    turns = scenario_data["sampleDialogue"]
    max_len = max((len(t["textVi"] if is_vietnamese else t["textEn"]) for t in turns), default=0)
    if max_len > 230 and len(turns) >= 6:
        mid = (len(turns) + 1) // 2
        _render_full_script_page(prs, scenario_data, scenario_num, left_char_info, right_char_info, turns[:mid], 0, vocab_words, is_vietnamese, " (1/2)", single_col=True)
        _render_full_script_page(prs, scenario_data, scenario_num, left_char_info, right_char_info, turns[mid:], mid, vocab_words, is_vietnamese, " (2/2)", single_col=True)
    else:
        _render_full_script_page(prs, scenario_data, scenario_num, left_char_info, right_char_info, turns, 0, vocab_words, is_vietnamese)


def build_standard_scenario(prs, scenario_data, scenario_num, left_char, right_char, scene_specs, tag_suffix="ENGLISH", include_reflex=True):
    """Build Divider + Dialogue Scenes + Dark Reflex Scenes + Full Script EN/VI for one scenario."""
    vocab_words = [v["word"] for v in scenario_data.get("vocabulary", [])]
    add_scenario_divider_slide(prs, scenario_data, scenario_num, left_char, right_char, tag_suffix=tag_suffix)

    modes = (False, True) if include_reflex else (False,)
    for reflex in modes:
        for s_idx, (s_title, s_sit, s_turns) in enumerate(scene_specs, start=1):
            meta = {
                "scenario_num": scenario_num,
                "scene_num": s_idx,
                "total_scenes": len(scene_specs),
                "title": s_title,
                "situation": s_sit,
            }
            add_character_scene_slide(prs, meta, left_char, right_char, s_turns, vocab_words=vocab_words, reflex_mode=reflex)

    add_full_script_slide(prs, scenario_data, scenario_num, left_char, right_char, vocab_words=vocab_words, is_vietnamese=False)
    add_full_script_slide(prs, scenario_data, scenario_num, left_char, right_char, vocab_words=vocab_words, is_vietnamese=True)
