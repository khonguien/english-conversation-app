# -*- coding: utf-8 -*-
"""Generate Convenience Store.pptx presentation with vivid Irasutoya illustrations.

Features:
- Standard 16:9 widescreen layout (13.333" x 7.5").
- Minimalist Cover Slide (Slide 1) with no Agenda/Outline slide.
- 21 Hero Card Vocabulary slides (1 word per slide for all vocab in Scenarios 1-3)
  with high-res Irasutoya PNGs on the left, phonetics, collocations, and
  contextual examples on the right.
- 15 Dynamic Character Scene Dialogue slides (5 scenes per scenario) featuring
  turn-by-turn Irasutoya character avatars strictly bounded and directly adjacent
  to callout speech bubbles (MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT with
  adjustments -0.06 / 1.06).
- 15 Reflex Roleplay Drill slides (EN prompt for Cashier / VI cue for Customer).
- 6 Dedicated Full Script Review slides (3 Full English + 3 Full Vietnamese)
  for continuous shadowing and bilingual cross-referencing.
- Defensive file lock handling: auto-fallback to Convenience Store_v2.pptx if locked.
- Synchronized with Single Source of Truth: scripts/data_convenience_store.py.
"""

import os
import sys
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
CACHE_DIR = os.path.join(SCRIPT_DIR, "cached_images", "irasutoya")
OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Convenience Store.pptx")
FALLBACK_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Convenience Store_v2.pptx")

sys.path.append(os.path.join(PROJECT_DIR, "scripts"))
from data_convenience_store import CONVENIENCE_STORE_DATA

# Typography & Color Palette (Convenience Store Fresh Blue & Warm Amber)
FONT_HEADING = "Segoe UI"
FONT_BODY = "Segoe UI"

COLOR_PRIMARY = RGBColor(30, 58, 138)          # #1E3A8A (Deep Navy Blue)
COLOR_BLUE_ACCENT = RGBColor(37, 99, 235)      # #2563EB (Vibrant Blue)
COLOR_AMBER_ACCENT = RGBColor(217, 119, 6)     # #D97706 (Warm Amber)
COLOR_NAVY_DARK = RGBColor(15, 23, 42)         # #0F172A
COLOR_CARD_BG = RGBColor(248, 250, 252)        # #F8FAFC
COLOR_CARD_BORDER = RGBColor(226, 232, 240)    # #E2E8F0
COLOR_TEXT_MUTED = RGBColor(100, 116, 139)     # #64748B
COLOR_VI_STAFF = RGBColor(37, 99, 235)         # #2563EB
COLOR_VI_CUSTOMER = RGBColor(180, 83, 9)       # #B45309
COLOR_WHITE = RGBColor(255, 255, 255)

# Speech Bubble Themes
BUBBLE_STAFF_BG = RGBColor(238, 246, 255)      # #EEF6FF (Soft Blue)
BUBBLE_STAFF_LINE = RGBColor(96, 165, 250)     # #60A5FA
BUBBLE_CUSTOMER_BG = RGBColor(254, 249, 238)   # #FEF9EE (Soft Warm Amber)
BUBBLE_CUSTOMER_LINE = RGBColor(245, 158, 11)  # #F59E0B


def get_asset(filename):
    """Retrieve absolute path to cached asset if valid."""
    path = os.path.join(CACHE_DIR, filename)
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
    """Create 16:9 widescreen presentation."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs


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


# ==============================================================================
# 1. COVER SLIDE (Minimalist)
# ==============================================================================
def add_cover_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    left_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.8), Inches(0.8), Inches(5.0), Inches(5.9),
    )
    left_card.adjustments[0] = 0.03
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)

    deco_img = get_asset("cs_deco_store.png")
    if deco_img:
        add_fitted_picture(slide, deco_img, Inches(1.1), Inches(1.15), Inches(4.4), Inches(4.35), align_center=True)

    tag_box = slide.shapes.add_textbox(Inches(0.95), Inches(5.75), Inches(4.7), Inches(0.65))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.alignment = PP_ALIGN.CENTER
    r_tag = p_tag.add_run()
    r_tag.text = "CONVENIENCE STORE ENGLISH • 2026"
    r_tag.font.name = FONT_BODY
    r_tag.font.size = Pt(14)
    r_tag.font.bold = True
    r_tag.font.color.rgb = COLOR_TEXT_MUTED

    right_box = slide.shapes.add_textbox(Inches(6.3), Inches(3.0), Inches(6.2), Inches(1.5))
    tf = right_box.text_frame
    tf.word_wrap = True

    p1 = tf.paragraphs[0]
    p1.alignment = PP_ALIGN.LEFT
    r1 = p1.add_run()
    r1.text = "At the Convenience Store 🏪"
    r1.font.name = FONT_HEADING
    r1.font.size = Pt(36)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_PRIMARY


# ==============================================================================
# 2. HERO CARD VOCABULARY SLIDES (1 word / slide)
# ==============================================================================
def add_hero_vocab_slide(prs, index, total, vocab_data, img_filename):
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
    r_sub.text = vocab_data.get("category_vi", "Từ vựng trọng tâm Cửa Hàng Tiện Lợi")
    r_sub.font.name = FONT_BODY
    r_sub.font.size = Pt(14)
    r_sub.font.color.rgb = COLOR_TEXT_MUTED

    # Left Hero Image Card (40%) — clean centered PNG only, no caption
    left_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.8), Inches(1.5), Inches(4.8), Inches(5.35),
    )
    left_card.adjustments[0] = 0.03
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)

    img_path = get_asset(img_filename)
    if img_path:
        add_fitted_picture(slide, img_path, Inches(1.1), Inches(1.75), Inches(4.2), Inches(4.85), align_center=True)

    # Right Information Details Card (60%)
    right_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(5.9), Inches(1.5), Inches(6.6), Inches(5.35),
    )
    right_card.adjustments[0] = 0.03
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = COLOR_WHITE
    right_card.line.color.rgb = COLOR_CARD_BORDER
    right_card.line.width = Pt(1.5)

    tf = right_card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.35)
    tf.margin_top = tf.margin_bottom = Inches(0.35)

    p_word = tf.paragraphs[0]
    p_word.alignment = PP_ALIGN.LEFT
    r_word = p_word.add_run()
    r_word.text = vocab_data["word"]
    r_word.font.name = FONT_HEADING
    r_word.font.size = Pt(28)
    r_word.font.bold = True
    r_word.font.color.rgb = COLOR_PRIMARY

    p_ipa = tf.add_paragraph()
    p_ipa.space_before = Pt(4)
    r_pos = p_ipa.add_run()
    r_pos.text = f"[{vocab_data['partOfSpeech']}]  "
    r_pos.font.name = FONT_HEADING
    r_pos.font.size = Pt(14)
    r_pos.font.bold = True
    r_pos.font.color.rgb = COLOR_AMBER_ACCENT

    r_ipa = p_ipa.add_run()
    r_ipa.text = f"{vocab_data['ipa']}"
    r_ipa.font.name = FONT_BODY
    r_ipa.font.size = Pt(14)
    r_ipa.font.italic = True
    r_ipa.font.color.rgb = COLOR_TEXT_MUTED

    p_m = tf.add_paragraph()
    p_m.space_before = Pt(12)
    r_m_val = p_m.add_run()
    r_m_val.text = f"Meaning: {vocab_data['meaningVi']}"
    r_m_val.font.name = FONT_HEADING
    r_m_val.font.size = Pt(16)
    r_m_val.font.bold = True
    r_m_val.font.color.rgb = COLOR_NAVY_DARK

    if vocab_data.get("collocations"):
        p_col_head = tf.add_paragraph()
        p_col_head.space_before = Pt(14)
        r_ch = p_col_head.add_run()
        r_ch.text = "COLLOCATIONS:"
        r_ch.font.name = FONT_HEADING
        r_ch.font.size = Pt(14)
        r_ch.font.bold = True
        r_ch.font.color.rgb = COLOR_PRIMARY

        for col in vocab_data["collocations"][:2]:
            p_c = tf.add_paragraph()
            p_c.space_before = Pt(3)
            r_c = p_c.add_run()
            r_c.text = f"• {col}"
            r_c.font.name = FONT_BODY
            r_c.font.size = Pt(14)
            r_c.font.color.rgb = COLOR_NAVY_DARK

    p_ex_head = tf.add_paragraph()
    p_ex_head.space_before = Pt(14)
    r_eh = p_ex_head.add_run()
    r_eh.text = "EXAMPLE:"
    r_eh.font.name = FONT_HEADING
    r_eh.font.size = Pt(14)
    r_eh.font.bold = True
    r_eh.font.color.rgb = COLOR_PRIMARY

    p_ex_en = tf.add_paragraph()
    p_ex_en.space_before = Pt(4)
    r_en = p_ex_en.add_run()
    r_en.text = f"\"{vocab_data['exampleEn']}\""
    r_en.font.name = FONT_BODY
    r_en.font.size = Pt(14)
    r_en.font.color.rgb = COLOR_NAVY_DARK

    p_ex_vi = tf.add_paragraph()
    p_ex_vi.space_before = Pt(2)
    r_vi = p_ex_vi.add_run()
    r_vi.text = f"({vocab_data['exampleVi']})"
    r_vi.font.name = FONT_BODY
    r_vi.font.size = Pt(14)
    r_vi.font.italic = True
    r_vi.font.color.rgb = COLOR_TEXT_MUTED


# ==============================================================================
# 3. CHARACTER SCENE DIALOGUE SLIDES (Turn-by-turn dynamic avatar placement)
# ==============================================================================
def add_character_scene_slide(prs, scene_meta, left_char_info, right_char_info, dialogue_turns, reflex_mode=False):
    """
    Creates a dynamic conversational scene slide where each turn has the speaker's
    avatar directly adjacent to their callout speech bubble:
    - Cashier (Left):  [Avatar (Left)] -> [Callout Bubble]
    - Customer (Right): [Callout Bubble] <- [Avatar (Right)]
    When reflex_mode=True:
    - Cashier (ai):     shows ONLY English (prompt)
    - Customer (user):  shows ONLY Vietnamese (reflex cue)
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    mode_tag = "PHẢN XẠ" if reflex_mode else "HỘI THOẠI"
    badge = f"{mode_tag} {scene_meta['scenario_num']} • PHÂN CẢNH {scene_meta['scene_num']}/{scene_meta['total_scenes']}"
    add_header(slide, scene_meta["title"], badge, scene_meta["situation"])

    num_turns = len(dialogue_turns)
    if num_turns == 2:
        top_positions = [Inches(1.65), Inches(4.25)]
        avatar_w = Inches(1.5)
        avatar_h = Inches(2.2)
        bubble_h = Inches(2.2)
        bubble_w = Inches(9.8)
    else:
        top_positions = [Inches(1.48), Inches(3.32), Inches(5.16)]
        avatar_w = Inches(1.25)
        avatar_h = Inches(1.68)
        bubble_h = Inches(1.68)
        bubble_w = Inches(9.85)

    for i, turn in enumerate(dialogue_turns):
        top_pos = top_positions[i]
        is_staff = turn["speaker"] == "ai"

        if is_staff:
            avatar_path = get_asset(left_char_info["img"])
            if avatar_path:
                add_fitted_picture(slide, avatar_path, Inches(0.8), top_pos, avatar_w, avatar_h, align_center=True)

            bubble_left = Inches(0.8) + avatar_w + Inches(0.25)
            bubble = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT,
                bubble_left, top_pos, bubble_w, bubble_h,
            )
            bubble.fill.solid()
            bubble.fill.fore_color.rgb = BUBBLE_STAFF_BG
            bubble.line.color.rgb = BUBBLE_STAFF_LINE
            bubble.line.width = Pt(1.5)
            bubble.adjustments[0] = -0.06  # Pointer reaches to the Left towards Staff avatar
            bubble.adjustments[1] = 0.35   # Level with avatar face/head
            bubble.adjustments[2] = 0.12   # Rounded corners

            prefix = f"🏪 {turn['roleName']}:"
            prefix_col = COLOR_PRIMARY
        else:
            bubble_left = Inches(0.8)
            bubble = slide.shapes.add_shape(
                MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT,
                bubble_left, top_pos, bubble_w, bubble_h,
            )
            bubble.fill.solid()
            bubble.fill.fore_color.rgb = BUBBLE_CUSTOMER_BG
            bubble.line.color.rgb = BUBBLE_CUSTOMER_LINE
            bubble.line.width = Pt(1.5)
            bubble.adjustments[0] = 1.06   # Pointer reaches to the Right towards Customer avatar
            bubble.adjustments[1] = 0.35   # Level with avatar face/head
            bubble.adjustments[2] = 0.12   # Rounded corners

            avatar_path = get_asset(right_char_info["img"])
            if avatar_path:
                avatar_left = bubble_left + bubble_w + Inches(0.25)
                add_fitted_picture(slide, avatar_path, avatar_left, top_pos, avatar_w, avatar_h, align_center=True)

            prefix = f"👤 {turn['roleName']}:"
            prefix_col = COLOR_AMBER_ACCENT

        tf = bubble.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.14)
        tf.margin_bottom = Inches(0.10)

        p_spk = tf.paragraphs[0]
        p_spk.alignment = PP_ALIGN.LEFT
        r_spk = p_spk.add_run()
        r_spk.text = prefix
        r_spk.font.name = FONT_HEADING
        r_spk.font.size = Pt(14)
        r_spk.font.bold = True
        r_spk.font.color.rgb = prefix_col

        if not reflex_mode or is_staff:
            p_en = tf.add_paragraph()
            p_en.space_before = Pt(3)
            r_en = p_en.add_run()
            r_en.text = turn["textEn"]
            r_en.font.name = FONT_BODY
            r_en.font.size = Pt(15 if num_turns <= 2 else 14)
            r_en.font.bold = True
            r_en.font.color.rgb = COLOR_NAVY_DARK

        if not reflex_mode or not is_staff:
            p_vi = tf.add_paragraph()
            p_vi.space_before = Pt(3)
            r_vi = p_vi.add_run()
            r_vi.text = f"↳ {turn['textVi']}"
            r_vi.font.name = FONT_BODY
            r_vi.font.size = Pt(14)
            r_vi.font.italic = True
            r_vi.font.color.rgb = COLOR_VI_STAFF if is_staff else COLOR_VI_CUSTOMER


# ==============================================================================
# 4. FULL SCRIPT REVIEW SLIDES (Shadowing & Bilingual Reference)
# ==============================================================================
def add_full_script_slide(prs, scenario_title, scenario_num, turns, is_vietnamese=False):
    """Creates a full continuous script slide for shadowing or cross-referencing."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])

    if not is_vietnamese:
        badge = f"HỘI THOẠI {scenario_num} • TOÀN VĂN TIẾNG ANH"
        title = f"FULL SCRIPT (EN) — {scenario_title.upper()}"
        subtitle = "Luyện đọc liền mạch, phát âm ngữ điệu (Shadowing & Fluency Practice)"
    else:
        badge = f"HỘI THOẠI {scenario_num} • BẢN DỊCH TIẾNG VIỆT"
        title = f"BẢN DỊCH TIẾNG VIỆT — {scenario_title.upper()}"
        subtitle = "Đối chiếu ngữ nghĩa tự nhiên, cách dùng từ và phản xạ thực tế"

    add_header(slide, title, badge, subtitle, title_size=18)

    card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.8), Inches(1.45), Inches(11.733), Inches(5.65),
    )
    card.adjustments[0] = 0.03
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_CARD_BG
    card.line.color.rgb = COLOR_CARD_BORDER
    card.line.width = Pt(1.5)

    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.18)
    tf.margin_bottom = Inches(0.18)

    num_turns = len(turns)
    font_size = 14
    space_val = 2 if num_turns >= 9 else 4

    role_vi_map = {
        "Cashier": "Nhân viên thu ngân",
        "Customer": "Khách hàng",
    }

    for i, t in enumerate(turns):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
            p.space_before = Pt(space_val)

        p.alignment = PP_ALIGN.LEFT
        p.line_spacing = 1.05
        is_staff = t["speaker"] == "ai"

        r_spk = p.add_run()
        if not is_vietnamese:
            r_spk.text = f"{t['roleName']}: "
        else:
            role_vi = role_vi_map.get(t["roleName"], t["roleName"])
            r_spk.text = f"{role_vi}: "

        r_spk.font.name = FONT_HEADING
        r_spk.font.size = Pt(font_size)
        r_spk.font.bold = True
        r_spk.font.color.rgb = COLOR_PRIMARY if is_staff else COLOR_AMBER_ACCENT

        r_txt = p.add_run()
        if not is_vietnamese:
            r_txt.text = t["textEn"]
            r_txt.font.name = FONT_BODY
            r_txt.font.size = Pt(font_size)
            r_txt.font.color.rgb = COLOR_NAVY_DARK
        else:
            r_txt.text = t["textVi"]
            r_txt.font.name = FONT_BODY
            r_txt.font.size = Pt(font_size)
            r_txt.font.italic = True
            r_txt.font.color.rgb = COLOR_NAVY_DARK


# ==============================================================================
# MAIN GENERATION PIPELINE
# ==============================================================================
def main():
    print("Creating vivid presentation for At the Convenience Store...")
    prs = create_deck()

    # 1. Cover (Minimalist, no agenda slide)
    print("Building Slide 1: Cover...")
    add_cover_slide(prs)

    # 2. Hero Card Vocabulary Slides (all vocab in Scenarios 1-3)
    all_vocab = []
    for scen in CONVENIENCE_STORE_DATA["scenarios"]:
        if scen["order"] in (1, 2, 3):
            cat_vi = scen["section"]
            for v in scen.get("vocabulary", []):
                v_copy = dict(v)
                v_copy["category_vi"] = cat_vi
                all_vocab.append(v_copy)

    print(f"Building Slides 2-{1 + len(all_vocab)}: {len(all_vocab)} Hero Vocabulary Slides (Scenarios 1-3)...")

    vocab_img_map = {
        "heat up": "cs_vocab_microwave.png",
        "counter": "cs_deco_store.png",
        "combo": "cs_vocab_bento.png",
        "chopsticks": "cs_vocab_utensils.png",
        "napkin": "cs_vocab_napkin.png",
        "utensils": "cs_vocab_utensils.png",
        "pick up": "cs_vocab_package.png",
        "package": "cs_vocab_package.png",
        "pickup code": "cs_vocab_top_up.png",
        "ID": "cs_vocab_id_card.png",
        "top up": "cs_vocab_top_up.png",
        "bill": "cs_vocab_receipt.png",
        "barcode": "cs_vocab_barcode.png",
        "scan": "cs_vocab_barcode.png",
        "points": "cs_vocab_points.png",
        "bag": "cs_vocab_bag.png",
        "contactless": "cs_vocab_contactless.png",
        "tap to pay": "cs_vocab_contactless.png",
        "e-wallet": "cs_vocab_top_up.png",
        "change": "cs_vocab_change.png",
        "receipt": "cs_vocab_receipt.png",
    }

    for idx, v in enumerate(all_vocab, start=1):
        img_file = vocab_img_map.get(v["word"], "cs_deco_store.png")
        add_hero_vocab_slide(prs, idx, len(all_vocab), v, img_file)

    char_cashier = {"img": "cs_char_cashier.png", "role": "Cashier"}
    char_customer = {"img": "cs_char_customer.png", "role": "Customer"}

    # 3. Scenario 1: Hot Food Counter & Reheating (10 turns -> 5 scenes + 5 reflex + 2 Full Script)
    print("Building Scenario 1 (Hot Food Counter & Reheating)...")
    scen1 = CONVENIENCE_STORE_DATA["scenarios"][1]
    turns1 = scen1["sampleDialogue"]
    scen1_scenes = [
        ("Hot Food: Nhờ Hâm Nóng Hộp Cơm Gà", "Khách nhờ nhân viên hâm nóng hộp cơm gà ở quầy.", turns1[0:2]),
        ("Hot Food: Chọn Độ Nóng & Gọi Thêm Combo", "Khách chọn hâm nóng kỹ và gọi combo bánh mì kẹp trà đá.", turns1[2:4]),
        ("Hot Food: Quay Lò Vi Sóng & Đợi Tại Quầy", "Nhân viên bỏ cơm vào lò vi sóng, khách đợi ngay tại quầy.", turns1[4:6]),
        ("Hot Food: Xin Đũa, Khăn Giấy & Dụng Cụ Ăn", "Khách xin đũa, khăn giấy và thêm dụng cụ ăn uống cho bạn.", turns1[6:8]),
        ("Hot Food: Nhận Đồ Ăn Nóng & Cảm Ơn", "Nhân viên đưa đồ ăn nóng cẩn thận và chúc khách ngon miệng.", turns1[8:10]),
    ]
    for reflex in (False, True):
        for s_idx, (s_title, s_sit, s_turns) in enumerate(scen1_scenes, start=1):
            meta = {
                "scenario_num": "01",
                "scene_num": s_idx,
                "total_scenes": len(scen1_scenes),
                "title": s_title,
                "situation": s_sit,
            }
            add_character_scene_slide(prs, meta, char_cashier, char_customer, s_turns, reflex_mode=reflex)
    add_full_script_slide(prs, scen1["titleEn"], "01", turns1, is_vietnamese=False)
    add_full_script_slide(prs, scen1["titleVi"], "01", turns1, is_vietnamese=True)

    # 4. Scenario 2: Parcel Pickup & Top-Up Services (10 turns -> 5 scenes + 5 reflex + 2 Full Script)
    print("Building Scenario 2 (Parcel Pickup & Top-Up Services)...")
    scen2 = CONVENIENCE_STORE_DATA["scenarios"][2]
    turns2 = scen2["sampleDialogue"]
    scen2_scenes = [
        ("Pickup & Top-Up: Hỏi Nhận Gói Hàng Tại Quầy", "Khách đến cửa hàng tiện lợi để nhận gói hàng đặt online.", turns2[0:2]),
        ("Pickup & Top-Up: Xuất Trình Mã Nhận Hàng & ID", "Nhân viên kiểm tra mã nhận hàng trên điện thoại và giấy tờ tùy thân.", turns2[2:4]),
        ("Pickup & Top-Up: Ký Nhận Hàng & Hỏi Dịch Vụ Thêm", "Khách ký nhận gói hàng rồi hỏi nạp tiền điện thoại và đóng tiền điện.", turns2[4:6]),
        ("Pickup & Top-Up: Chọn Mệnh Giá Nạp & Đưa Mã Vạch", "Khách nạp 20 đô vào điện thoại và đưa mã vạch hóa đơn tiền điện.", turns2[6:8]),
        ("Pickup & Top-Up: Quét Mã Vạch & Hoàn Tất Giao Dịch", "Nhân viên quét mã vạch và xử lý xong cả hai dịch vụ nhanh chóng.", turns2[8:10]),
    ]
    for reflex in (False, True):
        for s_idx, (s_title, s_sit, s_turns) in enumerate(scen2_scenes, start=1):
            meta = {
                "scenario_num": "02",
                "scene_num": s_idx,
                "total_scenes": len(scen2_scenes),
                "title": s_title,
                "situation": s_sit,
            }
            add_character_scene_slide(prs, meta, char_cashier, char_customer, s_turns, reflex_mode=reflex)
    add_full_script_slide(prs, scen2["titleEn"], "02", turns2, is_vietnamese=False)
    add_full_script_slide(prs, scen2["titleVi"], "02", turns2, is_vietnamese=True)

    # 5. Scenario 3: Checkout, Contactless Payment & Bag (10 turns -> 5 scenes + 5 reflex + 2 Full Script)
    print("Building Scenario 3 (Checkout, Contactless Payment & Bag)...")
    scen3 = CONVENIENCE_STORE_DATA["scenarios"][3]
    turns3 = scen3["sampleDialogue"]
    scen3_scenes = [
        ("Checkout: Mang Đồ Ra Quầy Thanh Toán", "Khách thanh toán mấy gói bim bim và một chai nước.", turns3[0:2]),
        ("Checkout: Quét App Cửa Hàng Tích Điểm", "Nhân viên hỏi app tích điểm và quét mã cho khách.", turns3[2:4]),
        ("Checkout: Từ Chối Túi Nilon Vì Mang Túi Riêng", "Khách lịch sự từ chối túi đựng vì đã mang sẵn túi riêng.", turns3[4:6]),
        ("Checkout: Thanh Toán Không Chạm & Sự Cố Hết Pin", "Khách định chạm ví điện tử nhưng điện thoại hết pin nên trả tiền mặt.", turns3[6:8]),
        ("Checkout: Nhận Tiền Thừa & Hóa Đơn", "Nhân viên trả lại 11 đô 50 xu tiền thừa cùng hóa đơn.", turns3[8:10]),
    ]
    for reflex in (False, True):
        for s_idx, (s_title, s_sit, s_turns) in enumerate(scen3_scenes, start=1):
            meta = {
                "scenario_num": "03",
                "scene_num": s_idx,
                "total_scenes": len(scen3_scenes),
                "title": s_title,
                "situation": s_sit,
            }
            add_character_scene_slide(prs, meta, char_cashier, char_customer, s_turns, reflex_mode=reflex)
    add_full_script_slide(prs, scen3["titleEn"], "03", turns3, is_vietnamese=False)
    add_full_script_slide(prs, scen3["titleVi"], "03", turns3, is_vietnamese=True)

    # Defensive file saving
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    target_out = OUTPUT_PATH
    try:
        prs.save(target_out)
        print(f"SUCCESS: Presentation successfully generated at: {target_out}")
    except PermissionError:
        print(f"WARNING: {target_out} is locked by PowerPoint. Saving to fallback: {FALLBACK_PATH}")
        prs.save(FALLBACK_PATH)
        target_out = FALLBACK_PATH
        print(f"SUCCESS: Saved to fallback at: {target_out}")

    print(f"Total slides generated: {len(prs.slides)}")
    return target_out


if __name__ == "__main__":
    main()
