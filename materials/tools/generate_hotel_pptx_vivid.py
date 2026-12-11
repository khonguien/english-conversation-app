# -*- coding: utf-8 -*-
"""Generate Hotel.pptx presentation with vivid Irasutoya illustrations.

Features:
- Standard 16:9 widescreen layout (13.333" x 7.5").
- 12 Hero Card Vocabulary slides (1 word per slide) with high-res Irasutoya PNGs on the left,
  phonetics, collocations, and contextual examples on the right.
- 9 Character Scene Dialogue slides (4 Scenarios split into 2-3 scenes each) featuring full-body
  Irasutoya characters standing on left/right, and alternating comic-style speech bubbles in the center.
- Cover, Agenda, Deep Dive (Bathroom Plumbing), and Practice Challenge slides.
- Synchronized with Single Source of Truth: scripts/data_hotel.py.
"""

import os
import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.oxml import parse_xml
from pptx.oxml.ns import nsdecls

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
CACHE_DIR = os.path.join(SCRIPT_DIR, "cached_images", "irasutoya")
OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Hotel.pptx")

# Typography & Color Palette
FONT_HEADING = "Segoe UI"
FONT_BODY = "Segoe UI"

COLOR_NAVY_DARK = RGBColor(15, 23, 42)      # #0F172A
COLOR_NAVY_PRIMARY = RGBColor(30, 58, 138)  # #1E3A8A
COLOR_NAVY_LIGHT = RGBColor(59, 130, 246)   # #3B82F6
COLOR_AMBER_ACCENT = RGBColor(217, 119, 6)  # #D97706
COLOR_AMBER_LIGHT = RGBColor(245, 158, 11)  # #F59E0B
COLOR_CARD_BG = RGBColor(248, 250, 252)     # #F8FAFC
COLOR_CARD_BORDER = RGBColor(226, 232, 240) # #E2E8F0
COLOR_TEXT_MUTED = RGBColor(100, 116, 139)  # #64748B
COLOR_VI_SUBTITLE = RGBColor(37, 99, 235)   # #2563EB
COLOR_WHITE = RGBColor(255, 255, 255)

# Speech Bubble Themes
BUBBLE_STAFF_BG = RGBColor(238, 246, 255)   # #EEF6FF
BUBBLE_STAFF_LINE = RGBColor(96, 165, 250)  # #60A5FA
BUBBLE_GUEST_BG = RGBColor(254, 249, 238)   # #FEF9EE
BUBBLE_GUEST_LINE = RGBColor(245, 158, 11)  # #F59E0B

def get_asset(filename):
    path = os.path.join(CACHE_DIR, filename)
    if os.path.exists(path):
        return path
    return None

def create_deck():
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def add_header(slide, title_text, category_badge="", subtitle_text=""):
    """Standard aesthetic header banner for 16:9 slides."""
    # Header bar container
    header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.9))
    tf = header_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    p = tf.paragraphs[0]
    if category_badge:
        run_badge = p.add_run()
        run_badge.text = f"[{category_badge}]  "
        run_badge.font.name = FONT_HEADING
        run_badge.font.size = Pt(13)
        run_badge.font.bold = True
        run_badge.font.color.rgb = COLOR_AMBER_ACCENT
        
    run_title = p.add_run()
    run_title.text = title_text
    run_title.font.name = FONT_HEADING
    run_title.font.size = Pt(22)
    run_title.font.bold = True
    run_title.font.color.rgb = COLOR_NAVY_PRIMARY

    if subtitle_text:
        p_sub = tf.add_paragraph()
        run_sub = p_sub.add_run()
        run_sub.text = subtitle_text
        run_sub.font.name = FONT_BODY
        run_sub.font.size = Pt(12)
        run_sub.font.color.rgb = COLOR_TEXT_MUTED

# ==============================================================================
# 1. COVER SLIDE
# ==============================================================================
def add_cover_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6]) # blank layout
    
    # Left decorative card
    left_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.8), Inches(0.8), Inches(5.0), Inches(5.9)
    )
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)
    
    hotel_img = get_asset("deco_hotel.png")
    if hotel_img:
        slide.shapes.add_picture(hotel_img, Inches(1.1), Inches(1.3), width=Inches(4.4))
        
    tag_box = slide.shapes.add_textbox(Inches(1.0), Inches(5.7), Inches(4.6), Inches(0.8))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.alignment = PP_ALIGN.CENTER
    r_tag = p_tag.add_run()
    r_tag.text = "THE GRAND HORIZON HOTEL & RESORT\nEnglish in Conservation Series"
    r_tag.font.name = FONT_BODY
    r_tag.font.size = Pt(11)
    r_tag.font.bold = True
    r_tag.font.color.rgb = COLOR_TEXT_MUTED

    # Right Content Card
    right_card = slide.shapes.add_textbox(Inches(6.2), Inches(1.0), Inches(6.3), Inches(5.5))
    tf = right_card.text_frame
    tf.word_wrap = True
    
    # Series Pill
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "CURRICULUM 2026 • SONG NGỮ ANH - VIỆT"
    r0.font.name = FONT_HEADING
    r0.font.size = Pt(12)
    r0.font.bold = True
    r0.font.color.rgb = COLOR_AMBER_ACCENT
    
    # Main Title
    p1 = tf.add_paragraph()
    p1.space_before = Pt(12)
    r1 = p1.add_run()
    r1.text = "At the Hotel 🏨"
    r1.font.name = FONT_HEADING
    r1.font.size = Pt(38)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_NAVY_PRIMARY

    # Subtitle
    p2 = tf.add_paragraph()
    p2.space_before = Pt(8)
    r2 = p2.add_run()
    r2.text = "Tiếng Anh Giao Tiếp Thực Chiến Trong Khách Sạn\nMinh họa trực quan sinh động chuẩn phong cách Irasutoya"
    r2.font.name = FONT_BODY
    r2.font.size = Pt(16)
    r2.font.color.rgb = COLOR_NAVY_DARK

    # Highlights Badges
    p3 = tf.add_paragraph()
    p3.space_before = Pt(24)
    highlights = [
        "✨ 12 Thẻ Từ Vựng Hero Card kèm ảnh minh họa",
        "💬 4 Đoạn Hội Thoại Đối Đáp Nhân Vật Sinh Động",
        "⚡ 65 Mẫu Câu Giao Tiếp Phản Xạ (Lễ tân & Khách)",
        "🔧 Cẩm nang Xử lý 9 Sự cố Buồng tắm Thường gặp"
    ]
    for h in highlights:
        ph = tf.add_paragraph()
        ph.space_before = Pt(6)
        rh = ph.add_run()
        rh.text = h
        rh.font.name = FONT_BODY
        rh.font.size = Pt(14)
        rh.font.bold = True
        rh.font.color.rgb = COLOR_NAVY_PRIMARY

# ==============================================================================
# 2. AGENDA SLIDE
# ==============================================================================
def add_agenda_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "LESSON OUTLINE / MỤC LỤC BÀI HỌC", "TỔNG QUAN BÀI GIẢNG", "Cấu trúc 4 phần bài học kết hợp minh họa trực quan phong cách Irasutoya")
    
    cards_data = [
        {
            "num": "01",
            "title": "CORE VOCABULARY",
            "title_vi": "12 Thẻ Từ Vựng Trọng Tâm (Hero Cards)",
            "desc": "• Nhận phòng & Hướng biển (reservation, key card, sea view)\n• Buồng phòng & Đồ ăn (housekeeping, bed sheets, room service)\n• Sự cố buồng tắm (clogged toilet, leak, water pressure)\n• Dịch vụ & Trả phòng (amenities, recommend, check-out)",
            "color": COLOR_NAVY_PRIMARY,
            "badge": "12 Slides Trực Quan"
        },
        {
            "num": "02",
            "title": "REAL-LIFE CONVERSATIONS",
            "title_vi": "4 Kịch Bản Đối Đáp Nhân Vật Sinh Động",
            "desc": "• Kịch bản 1: Check-in & nhận phòng view biển (3 cảnh + 2 Full Script)\n• Kịch bản 2: Buồng phòng & Room Service (2 cảnh + 2 Full Script)\n• Kịch bản 3: Bồn cầu nghẹt & rò rỉ nước (2 cảnh + 2 Full Script)\n• Kịch bản 4: Hỏi đường & Check-out thẻ (2 cảnh + 2 Full Script)",
            "color": COLOR_AMBER_ACCENT,
            "badge": "9 Cảnh + 8 Slide Full"
        },
        {
            "num": "03",
            "title": "65 ESSENTIAL PHRASES",
            "title_vi": "65 Mẫu Câu Giao Tiếp Phản Xạ Thực Chiến",
            "desc": "• 38 Mẫu câu dành cho Nhân viên (Lễ tân, Buồng phòng, Kỹ thuật)\n• 27 Mẫu câu dành cho Khách lưu trú (Check-in, Yêu cầu, Khiếu nại)\n• Phân loại theo từng chặng trải nghiệm của khách hàng.",
            "color": COLOR_NAVY_LIGHT,
            "badge": "Phản Xạ Tức Thì"
        },
        {
            "num": "04",
            "title": "DEEP DIVE & CHALLENGE",
            "title_vi": "Xử Lý Sự Cố Phòng Tắm & Thử Thách",
            "desc": "• 9 Vấn đề sự cố hệ thống thoát nước thường gặp trong khách sạn\n• Công thức khiếu nại lịch sự 3 bước (Problem -> Request -> Action)\n• Action Challenge: Thử thách phản xạ thực tế tại sảnh khách sạn.",
            "color": RGBColor(16, 185, 129),
            "badge": "Kỹ Năng Đời Thực"
        }
    ]
    
    positions = [
        (Inches(0.8), Inches(1.6)),
        (Inches(6.8), Inches(1.6)),
        (Inches(0.8), Inches(4.4)),
        (Inches(6.8), Inches(4.4))
    ]
    
    for i, data in enumerate(cards_data):
        left, top = positions[i]
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(5.7), Inches(2.55))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1.5)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        
        p_top = tf.paragraphs[0]
        r_num = p_top.add_run()
        r_num.text = f"PHẦN {data['num']} • "
        r_num.font.name = FONT_HEADING
        r_num.font.size = Pt(11)
        r_num.font.bold = True
        r_num.font.color.rgb = data["color"]
        
        r_title = p_top.add_run()
        r_title.text = data["title"]
        r_title.font.name = FONT_HEADING
        r_title.font.size = Pt(13)
        r_title.font.bold = True
        r_title.font.color.rgb = COLOR_NAVY_DARK
        
        p_vi = tf.add_paragraph()
        r_vi = p_vi.add_run()
        r_vi.text = data["title_vi"]
        r_vi.font.name = FONT_HEADING
        r_vi.font.size = Pt(12)
        r_vi.font.bold = True
        r_vi.font.color.rgb = data["color"]
        
        p_desc = tf.add_paragraph()
        p_desc.space_before = Pt(4)
        r_desc = p_desc.add_run()
        r_desc.text = data["desc"]
        r_desc.font.name = FONT_BODY
        r_desc.font.size = Pt(10.5)
        r_desc.font.color.rgb = COLOR_NAVY_DARK

# ==============================================================================
# 3. HERO CARD VOCABULARY SLIDES (1 word / slide)
# ==============================================================================
def add_hero_vocab_slide(prs, index, total, vocab_data, img_filename):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    badge = f"CORE VOCABULARY ({index:02d}/{total:02d})"
    add_header(slide, f"{vocab_data['word'].upper()}", badge, vocab_data.get("category_vi", "Từ vựng trọng tâm Khách Sạn"))
    
    # Left Hero Image Card
    left_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(4.8), Inches(5.3))
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)
    
    img_path = get_asset(img_filename)
    if img_path:
        slide.shapes.add_picture(img_path, Inches(1.1), Inches(1.8), width=Inches(4.2))
        
    caption_box = slide.shapes.add_textbox(Inches(1.0), Inches(5.9), Inches(4.4), Inches(0.7))
    tf_cap = caption_box.text_frame
    tf_cap.word_wrap = True
    p_cap = tf_cap.paragraphs[0]
    p_cap.alignment = PP_ALIGN.CENTER
    r_cap = p_cap.add_run()
    r_cap.text = f"Minh họa: {vocab_data['meaningVi']}"
    r_cap.font.name = FONT_BODY
    r_cap.font.size = Pt(11)
    r_cap.font.italic = True
    r_cap.font.color.rgb = COLOR_TEXT_MUTED
    
    # Right Information Details Card
    right_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(5.9), Inches(1.5), Inches(6.6), Inches(5.3))
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = COLOR_WHITE
    right_card.line.color.rgb = COLOR_CARD_BORDER
    right_card.line.width = Pt(1.5)
    
    tf = right_card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.35)
    
    # 1. Main Word Title
    p_word = tf.paragraphs[0]
    r_word = p_word.add_run()
    r_word.text = vocab_data['word']
    r_word.font.name = FONT_HEADING
    r_word.font.size = Pt(28)
    r_word.font.bold = True
    r_word.font.color.rgb = COLOR_NAVY_PRIMARY
    
    # 2. Phonetics & Part of Speech Badge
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
    
    # 3. Vietnamese Meaning Box
    p_m = tf.add_paragraph()
    p_m.space_before = Pt(12)
    r_m_tag = p_m.add_run()
    r_m_tag.text = "Ý nghĩa: "
    r_m_tag.font.name = FONT_HEADING
    r_m_tag.font.size = Pt(14)
    r_m_tag.font.bold = True
    r_m_tag.font.color.rgb = COLOR_NAVY_DARK
    
    r_m_val = p_m.add_run()
    r_m_val.text = f"{vocab_data['meaningVi']}"
    r_m_val.font.name = FONT_HEADING
    r_m_val.font.size = Pt(16)
    r_m_val.font.bold = True
    r_m_val.font.color.rgb = COLOR_VI_SUBTITLE

    # 4. Collocations & Synonyms
    if vocab_data.get("collocations"):
        p_col_head = tf.add_paragraph()
        p_col_head.space_before = Pt(12)
        r_ch = p_col_head.add_run()
        r_ch.text = "CỤM TỪ THỰC CHIẾN (COLLOCATIONS):"
        r_ch.font.name = FONT_HEADING
        r_ch.font.size = Pt(13)
        r_ch.font.bold = True
        r_ch.font.color.rgb = COLOR_NAVY_PRIMARY
        
        for col in vocab_data["collocations"][:2]:
            p_c = tf.add_paragraph()
            p_c.space_before = Pt(3)
            r_c = p_c.add_run()
            r_c.text = f"• {col}"
            r_c.font.name = FONT_BODY
            r_c.font.size = Pt(14)
            r_c.font.color.rgb = COLOR_NAVY_DARK

    # 5. Example Sentence
    p_ex_head = tf.add_paragraph()
    p_ex_head.space_before = Pt(14)
    r_eh = p_ex_head.add_run()
    r_eh.text = "CÂU VÍ DỤ NGỮ CẢNH (EXAMPLE SENTENCE):"
    r_eh.font.name = FONT_HEADING
    r_eh.font.size = Pt(13)
    r_eh.font.bold = True
    r_eh.font.color.rgb = COLOR_AMBER_ACCENT
    
    p_ex_en = tf.add_paragraph()
    p_ex_en.space_before = Pt(4)
    r_en = p_ex_en.add_run()
    r_en.text = f"\"{vocab_data['exampleEn']}\""
    r_en.font.name = FONT_BODY
    r_en.font.size = Pt(15)
    r_en.font.bold = True
    r_en.font.color.rgb = COLOR_NAVY_DARK
    
    p_ex_vi = tf.add_paragraph()
    p_ex_vi.space_before = Pt(2)
    r_vi = p_ex_vi.add_run()
    r_vi.text = f"({vocab_data['exampleVi']})"
    r_vi.font.name = FONT_BODY
    r_vi.font.size = Pt(14)
    r_vi.font.italic = True
    r_vi.font.color.rgb = COLOR_VI_SUBTITLE

# ==============================================================================
# 4. CHARACTER SCENE DIALOGUE SLIDES (Turn-by-turn dynamic avatar placement)
# ==============================================================================
def add_character_scene_slide(prs, scene_meta, left_char_info, right_char_info, dialogue_turns):
    """
    Creates a dynamic conversational scene slide where each turn has the speaker's
    avatar directly adjacent to their speech bubble:
    - If Staff speaks: [Staff Avatar (Left)] -> [Speech Bubble]
    - If Guest speaks: [Speech Bubble] <- [Guest Avatar (Right)]
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    badge = f"HỘI THOẠI {scene_meta['scenario_num']} • PHÂN CẢNH {scene_meta['scene_num']}/{scene_meta['total_scenes']}"
    add_header(slide, scene_meta["title"], badge, scene_meta["situation"])
    
    num_turns = len(dialogue_turns)
    
    # Calculate heights and spacing based on number of turns
    if num_turns == 2:
        top_positions = [Inches(1.6), Inches(4.3)]
        avatar_w = Inches(1.5)
        avatar_h = Inches(2.2)
        bubble_h = Inches(2.2)
        bubble_w = Inches(9.8)
    elif num_turns == 3:
        top_positions = [Inches(1.5), Inches(3.3), Inches(5.1)]
        avatar_w = Inches(1.3)
        avatar_h = Inches(1.55)
        bubble_h = Inches(1.55)
        bubble_w = Inches(9.8)
    else: # 4 turns
        top_positions = [Inches(1.4), Inches(2.75), Inches(4.1), Inches(5.45)]
        avatar_w = Inches(1.05)
        avatar_h = Inches(1.2)
        bubble_h = Inches(1.2)
        bubble_w = Inches(10.1)

    for i, turn in enumerate(dialogue_turns):
        top_pos = top_positions[i]
        is_staff = (turn["speaker"] == "ai" or "Receptionist" in turn["roleName"] or "Housekeeping" in turn["roleName"] or "Room Service" in turn["roleName"] or "Technician" in turn["roleName"])
        
        if is_staff:
            # 1. Staff Avatar on the Left
            avatar_path = get_asset(left_char_info["img"])
            if avatar_path:
                slide.shapes.add_picture(avatar_path, Inches(0.8), top_pos, width=avatar_w)
                
            # 2. Staff Speech Bubble to the right of Avatar
            bubble_left = Inches(0.8) + avatar_w + Inches(0.25)
            bubble = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, bubble_left, top_pos, bubble_w, bubble_h)
            bubble.fill.solid()
            bubble.fill.fore_color.rgb = BUBBLE_STAFF_BG
            bubble.line.color.rgb = BUBBLE_STAFF_LINE
            bubble.line.width = Pt(1.5)
            bubble.adjustments[0] = -0.06  # Pointer points to Left avatar
            bubble.adjustments[1] = 0.35   # Eye/mouth level
            bubble.adjustments[2] = 0.12   # Rounded corner
            
            prefix = f"🛎️ {turn['roleName']}:"
            prefix_col = COLOR_NAVY_PRIMARY
        else:
            # 1. Guest Speech Bubble on the Left
            bubble_left = Inches(0.8)
            bubble = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, bubble_left, top_pos, bubble_w, bubble_h)
            bubble.fill.solid()
            bubble.fill.fore_color.rgb = BUBBLE_GUEST_BG
            bubble.line.color.rgb = BUBBLE_GUEST_LINE
            bubble.line.width = Pt(1.5)
            bubble.adjustments[0] = 1.06   # Pointer points to Right avatar
            bubble.adjustments[1] = 0.35   # Eye/mouth level
            bubble.adjustments[2] = 0.12   # Rounded corner
            
            # 2. Guest Avatar on the Right of Bubble
            avatar_path = get_asset(right_char_info["img"])
            if avatar_path:
                avatar_left = bubble_left + bubble_w + Inches(0.25)
                slide.shapes.add_picture(avatar_path, avatar_left, top_pos, width=avatar_w)
                
            prefix = f"👤 {turn['roleName']}:"
            prefix_col = COLOR_AMBER_ACCENT
            
        tf = bubble.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.22)
        tf.margin_top = Inches(0.12)
        tf.margin_bottom = Inches(0.08)
        
        # Speaker Label
        p_spk = tf.paragraphs[0]
        r_spk = p_spk.add_run()
        r_spk.text = prefix
        r_spk.font.name = FONT_HEADING
        r_spk.font.size = Pt(13)
        r_spk.font.bold = True
        r_spk.font.color.rgb = prefix_col
        
        # English text
        p_en = tf.add_paragraph()
        p_en.space_before = Pt(2)
        r_en = p_en.add_run()
        r_en.text = turn["textEn"]
        r_en.font.name = FONT_BODY
        r_en.font.size = Pt(15 if num_turns <= 3 else 14)
        r_en.font.bold = True
        r_en.font.color.rgb = COLOR_NAVY_DARK
        
        # Vietnamese Translation
        p_vi = tf.add_paragraph()
        p_vi.space_before = Pt(2)
        r_vi = p_vi.add_run()
        r_vi.text = f"↳ {turn['textVi']}"
        r_vi.font.name = FONT_BODY
        r_vi.font.size = Pt(14)
        r_vi.font.italic = True
        r_vi.font.color.rgb = COLOR_VI_SUBTITLE if is_staff else RGBColor(180, 83, 9)

def add_full_script_slide(prs, scenario_title, scenario_num, turns, is_vietnamese=False):
    """
    Creates a full continuous script slide for shadowing, reading practice, or cross-referencing.
    - If is_vietnamese=False: Full English dialogue.
    - If is_vietnamese=True: Full Vietnamese translation.
    """
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    if not is_vietnamese:
        badge = f"HỘI THOẠI {scenario_num} • TOÀN VĂN TIẾNG ANH (FULL SCRIPT)"
        title = f"FULL SCRIPT (ENGLISH) — {scenario_title.upper()}"
        subtitle = "Luyện đọc liền mạch, phát âm ngữ điệu (Shadowing & Fluency Practice)"
    else:
        badge = f"HỘI THOẠI {scenario_num} • BẢN DỊCH TIẾNG VIỆT ĐẦY ĐỦ"
        title = f"BẢN DỊCH TIẾNG VIỆT TOÀN VĂN — {scenario_title.upper()}"
        subtitle = "Đối chiếu ngữ nghĩa tự nhiên, cách dùng từ và phản xạ thực tế"
        
    add_header(slide, title, badge, subtitle)
    
    # Outer Card Container
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.4))
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_CARD_BG
    card.line.color.rgb = COLOR_CARD_BORDER
    card.line.width = Pt(1.5)
    
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.4)
    tf.margin_top = Inches(0.25)
    tf.margin_bottom = Inches(0.25)
    
    num_turns = len(turns)
    font_size = 14
    space_val = 3 if num_turns >= 8 else 5
    
    for i, t in enumerate(turns):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
            p.space_before = Pt(space_val)
            
        is_staff = (t["speaker"] == "ai" or "Receptionist" in t["roleName"] or "Housekeeping" in t["roleName"] or "Room Service" in t["roleName"] or "Technician" in t["roleName"])
        
        # Speaker label
        r_spk = p.add_run()
        if not is_vietnamese:
            r_spk.text = f"{t['roleName']}: "
        else:
            role_vi = "Lễ tân" if "Receptionist" in t['roleName'] else ("Buồng phòng" if "Housekeeping" in t['roleName'] else ("Phục vụ phòng" if "Room Service" in t['roleName'] else ("Kỹ thuật" if "Technician" in t['roleName'] else "Khách lưu trú")))
            r_spk.text = f"{role_vi}: "
            
        r_spk.font.name = FONT_HEADING
        r_spk.font.size = Pt(font_size)
        r_spk.font.bold = True
        r_spk.font.color.rgb = COLOR_NAVY_PRIMARY if is_staff else COLOR_AMBER_ACCENT
        
        # Text line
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
# 5. DEEP DIVE & PRACTICE CHALLENGE SLIDES
# ==============================================================================
def add_deep_dive_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "DEEP DIVE: 9 SỰ CỐ PHÒNG TẮM & CÔNG THỨC KHIẾU NẠI LỊCH SỰ", "KỸ NĂNG CHUYÊN SÂU", "Bộ từ vựng xử lý sự cố thiết bị vệ sinh & Công thức giải quyết nhanh cùng Lễ tân")
    
    # Left Card: 9 Plumbing Issues
    left_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(5.6), Inches(5.3))
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)
    
    tf_l = left_card.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_right = tf_l.margin_top = tf_l.margin_bottom = Inches(0.25)
    
    p0 = tf_l.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "🔧 9 VẤN ĐỀ SỰ CỐ PHÒNG TẮM (PLUMBING ISSUES)"
    r0.font.name = FONT_HEADING
    r0.font.size = Pt(13)
    r0.font.bold = True
    r0.font.color.rgb = COLOR_NAVY_PRIMARY
    
    issues = [
        ("1. Clogged toilet", "Bồn cầu bị tắc / nghẹt không trôi"),
        ("2. Water leaking onto floor", "Nước rò rỉ tràn lênh láng trên mặt sàn"),
        ("3. Low water pressure", "Áp lực dòng nước chảy rất yếu"),
        ("4. No hot water", "Hệ thống nước nóng không hoạt động"),
        ("5. Toilet keeps running", "Nước bồn cầu cứ tự động chảy xả liên tục"),
        ("6. Dripping / Broken faucet", "Vòi nước bị rỉ nước liên tục hoặc bị gãy"),
        ("7. Shower head blocked", "Bát sen tắm bị nghẹt cặn bẩn"),
        ("8. Slow drain in sink", "Chậu rửa mặt thoát nước rất chậm"),
        ("9. Unpleasant bathroom odor", "Nhà vệ sinh bốc mùi hôi khó chịu")
    ]
    
    for en, vi in issues:
        p = tf_l.add_paragraph()
        p.space_before = Pt(4)
        r_en = p.add_run()
        r_en.text = f"• {en}: "
        r_en.font.name = FONT_BODY
        r_en.font.size = Pt(13)
        r_en.font.bold = True
        r_en.font.color.rgb = COLOR_NAVY_DARK
        
        r_vi = p.add_run()
        r_vi.text = vi
        r_vi.font.name = FONT_BODY
        r_vi.font.size = Pt(13)
        r_vi.font.color.rgb = COLOR_TEXT_MUTED
        
    # Right Card: 3-Step Formula & Sample Complaint
    right_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.7), Inches(1.5), Inches(5.8), Inches(5.3))
    right_card.fill.solid()
    right_card.fill.fore_color.rgb = COLOR_WHITE
    right_card.line.color.rgb = COLOR_AMBER_ACCENT
    right_card.line.width = Pt(1.5)
    
    tf_r = right_card.text_frame
    tf_r.word_wrap = True
    tf_r.margin_left = tf_r.margin_right = tf_r.margin_top = tf_r.margin_bottom = Inches(0.25)
    
    p_form = tf_r.paragraphs[0]
    r_form = p_form.add_run()
    r_form.text = "⭐ CÔNG THỨC KHIẾU NẠI LỊCH SỰ 3 BƯỚC"
    r_form.font.name = FONT_HEADING
    r_form.font.size = Pt(14)
    r_form.font.bold = True
    r_form.font.color.rgb = COLOR_AMBER_ACCENT
    
    steps = [
        ("Bước 1: Nêu vấn đề nhẹ nhàng", "\"There seems to be a problem with...\"\n(Có vẻ như đang có vấn đề với...)"),
        ("Bước 2: Nêu chi tiết cụ thể", "\"The toilet is clogged and there's no hot water.\"\n(Bồn cầu bị tắc và không có nước nóng.)"),
        ("Bước 3: Yêu cầu giải quyết lịch sự", "\"Could you please send someone to look at it as soon as possible?\"\n(Bạn có thể cử ai đó lên kiểm tra giúp tôi càng sớm càng tốt không?)")
    ]
    
    for s_title, s_desc in steps:
        p = tf_r.add_paragraph()
        p.space_before = Pt(8)
        r_st = p.add_run()
        r_st.text = f"{s_title}:\n"
        r_st.font.name = FONT_HEADING
        r_st.font.size = Pt(13)
        r_st.font.bold = True
        r_st.font.color.rgb = COLOR_NAVY_PRIMARY
        
        r_sd = p.add_run()
        r_sd.text = s_desc
        r_sd.font.name = FONT_BODY
        r_sd.font.size = Pt(13)
        r_sd.font.color.rgb = COLOR_NAVY_DARK

    p_tech = tf_r.add_paragraph()
    p_tech.space_before = Pt(10)
    r_th = p_tech.add_run()
    r_th.text = "💡 Cam kết của Khách sạn:\n"
    r_th.font.name = FONT_HEADING
    r_th.font.size = Pt(13)
    r_th.font.bold = True
    r_th.font.color.rgb = COLOR_VI_SUBTITLE
    
    r_td = p_tech.add_run()
    r_td.text = "\"If it cannot be fixed within 15 minutes, we will gladly switch you to another sea view room immediately.\""
    r_td.font.name = FONT_BODY
    r_td.font.size = Pt(13)
    r_td.font.italic = True
    r_td.font.color.rgb = COLOR_NAVY_DARK

def add_practice_challenge_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "ACTION CHALLENGE: THỰC HÀNH PHẢN XẠ THỰC TẾ", "TỔNG KẾT & ÁP DỤNG", "3 Thử thách nhập vai để thành thạo tiếng Anh khách sạn trong 24 giờ")
    
    challenges = [
        {
            "tag": "CHALLENGE 1",
            "title": "Nhận phòng & Xin đổi phòng",
            "task": "Đến quầy lễ tân, xuất trình đặt phòng mang tên bạn, đề xuất lịch sự xin đổi lên tầng cao hoặc phòng view biển và hỏi giờ phục vụ buffet sáng.",
            "prompt": "Key Phrase: \"Could I have a room on a higher floor with a sea view, please?\""
        },
        {
            "tag": "CHALLENGE 2",
            "title": "Gọi buồng phòng & Đồ ăn",
            "task": "Bấm số điện thoại nội bộ gọi Housekeeping xin thêm 2 chai nước suối, đổi ga giường mới và gọi 1 phần đồ ăn nhẹ qua dịch vụ Room Service.",
            "prompt": "Key Phrase: \"Could you bring two extra bottles of water and some fresh towels?\""
        },
        {
            "tag": "CHALLENGE 3",
            "title": "Phản ánh sự cố & Check-out",
            "task": "Thông báo vòi nước rò rỉ bằng công thức lịch sự 3 bước, yêu cầu thợ kỹ thuật lên xử lý; sau đó làm thủ tục trả phòng và xin hóa đơn thanh toán thẻ.",
            "prompt": "Key Phrase: \"There seems to be an issue with the water pressure. Could you have someone check it?\""
        }
    ]
    
    for i, c in enumerate(challenges):
        left = Inches(0.8 + i * 4.0)
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, Inches(1.6), Inches(3.7), Inches(5.1))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1.5)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.25)
        
        p_tag = tf.paragraphs[0]
        r_tag = p_tag.add_run()
        r_tag.text = c["tag"]
        r_tag.font.name = FONT_HEADING
        r_tag.font.size = Pt(11)
        r_tag.font.bold = True
        r_tag.font.color.rgb = COLOR_AMBER_ACCENT
        
        p_title = tf.add_paragraph()
        p_title.space_before = Pt(6)
        r_title = p_title.add_run()
        r_title.text = c["title"]
        r_title.font.name = FONT_HEADING
        r_title.font.size = Pt(16)
        r_title.font.bold = True
        r_title.font.color.rgb = COLOR_NAVY_PRIMARY
        
        p_task = tf.add_paragraph()
        p_task.space_before = Pt(10)
        r_task = p_task.add_run()
        r_task.text = c["task"]
        r_task.font.name = FONT_BODY
        r_task.font.size = Pt(14)
        r_task.font.color.rgb = COLOR_NAVY_DARK
        
        p_pr = tf.add_paragraph()
        p_pr.space_before = Pt(14)
        r_pr = p_pr.add_run()
        r_pr.text = c["prompt"]
        r_pr.font.name = FONT_BODY
        r_pr.font.size = Pt(13.5)
        r_pr.font.bold = True
        r_pr.font.color.rgb = COLOR_VI_SUBTITLE

# ==============================================================================
# MAIN GENERATION PIPELINE
# ==============================================================================
def main():
    from irasutoya_deck_engine import add_cover_slide, add_hero_vocab_slide, build_standard_scenario, create_deck
    print(f"Creating Editorial Courseware v2 presentation: {OUTPUT_PATH}")
    prs = create_deck()
    add_cover_slide(prs, "At the Hotel 🏨", "THE GRAND HORIZON HOTEL & RESORT\nEnglish in Conservation Series", "char_receptionist.png")

    import sys as _sys
    _sys.path.insert(0, os.path.join(PROJECT_DIR, "scripts"))
    from data_hotel import HOTEL_DATA

    vocab_img_map = {
        "reservation": "vocab_reservation.png",
        "key card": "vocab_key_card.png",
        "sea view": "vocab_sea_view.png",
        "breakfast served": "vocab_breakfast.png",
        "fresh towels": "vocab_towels.png",
        "make up the room": "vocab_housekeeping.png",
        "clogged": "vocab_clogged_toilet.png",
        "leaking": "vocab_leaking_water.png",
        "technician": "vocab_technician.png",
        "within walking distance": "vocab_walking_distance.png",
        "recommend": "vocab_recommend.png",
        "check out": "vocab_checkout.png",
    }
    all_vocab = []
    for scen in HOTEL_DATA["scenarios"]:
        if scen["order"] in (1, 2, 3, 4):
            for v in scen.get("vocabulary", []):
                v_copy = dict(v)
                v_copy["category_vi"] = scen.get("section", "Từ vựng Khách Sạn")
                all_vocab.append(v_copy)

    for idx, v in enumerate(all_vocab, start=1):
        add_hero_vocab_slide(prs, idx, len(all_vocab), v, vocab_img_map.get(v["word"], "char_receptionist.png"), "Từ vựng Khách Sạn")

    char_rec = {"img": "char_receptionist.png", "role": "Receptionist"}
    char_hk = {"img": "char_housekeeper.png", "role": "Housekeeper"}
    char_guest = {"img": "char_guest.png", "role": "Guest (Vân)"}

    s1 = HOTEL_DATA["scenarios"][1]; t1 = s1["sampleDialogue"]
    build_standard_scenario(prs, s1, "01", char_rec, char_guest, [
        ("Đón Khách & Xác Nhận Đặt Phòng", "Vân đến quầy lễ tân làm thủ tục nhận phòng đã đặt trước.", t1[0:2]),
        ("Đề Nghị Phòng View Biển", "Lễ tân kiểm tra hệ thống và nâng hạng phòng tầng 3 hướng biển.", t1[2:4]),
        ("Nhận Thẻ Từ & Hỏi Tiện Ích", "Lễ tân giao thẻ từ phòng 304 và hướng dẫn giờ ăn sáng, Wi-Fi.", t1[4:6]),
        ("Hoàn Tất Check-in & Chúc Nghỉ Dưỡng", "Khách cảm ơn và di chuyển lên phòng.", t1[6:8]),
    ], tag_suffix="HOTEL ENGLISH")

    s2 = HOTEL_DATA["scenarios"][2]; t2 = s2["sampleDialogue"]
    build_standard_scenario(prs, s2, "02", char_hk, char_guest, [
        ("Yêu Cầu Dọn Phòng & Thêm Khăn Sạch", "Vân nhờ nhân viên buồng phòng dọn phòng và xin thêm khăn tắm.", t2[0:3]),
        ("Đặt Dịch Vụ Phòng & Chúc Ngon Miệng", "Khách gọi thêm đồ ăn nhẹ lên phòng.", t2[3:6]),
        ("Hoàn Tất Phục Vụ Phòng", "Nhân viên xác nhận và chúc khách nghỉ ngơi thoải mái.", t2[6:]),
    ], tag_suffix="HOTEL ENGLISH")

    s3 = HOTEL_DATA["scenarios"][3]; t3 = s3["sampleDialogue"]
    build_standard_scenario(prs, s3, "03", char_rec, char_guest, [
        ("Báo Sự Cố Bồn Cầu Tắc & Rò Rỉ Nước", "Khách gọi xuống lễ tân báo sự cố đường ống nước trong phòng tắm.", t3[0:3]),
        ("Cử Kỹ Thuật Viên & Xin Lỗi Khách", "Lễ tân xin lỗi và cử kỹ thuật viên lên xử lý ngay.", t3[3:6]),
        ("Xác Nhận Khắc Phục Xong", "Sự cố được xử lý ổn thỏa, khách hài lòng.", t3[6:]),
    ], tag_suffix="HOTEL ENGLISH")

    s4 = HOTEL_DATA["scenarios"][4]; t4 = s4["sampleDialogue"]
    build_standard_scenario(prs, s4, "04", char_rec, char_guest, [
        ("Hỏi Đường Ra Biển & Gợi Ý Nhà Hàng", "Vân hỏi đường đi bộ ra biển và nhờ gợi ý quán hải sản ngon.", t4[0:3]),
        ("Trả Thẻ Phòng, Thanh Toán & Hóa Đơn", "Vân làm thủ tục check-out, thanh toán thẻ và nhận biên lai.", t4[3:]),
    ], tag_suffix="HOTEL ENGLISH")

    # 5. Slide 24: Deep Dive - Plumbing Issues & Polite Complaint Formula
    print("Building Slide 24: Deep Dive - Bathroom Issues...")
    add_deep_dive_slide(prs)

    # 6. Slide 25: Action Challenge
    print("Building Slide 25: Action Challenge...")
    add_practice_challenge_slide(prs)

    prs.save(OUTPUT_PATH)
    print(f"=== Successfully saved {len(prs.slides)} slides to {OUTPUT_PATH} ===")

if __name__ == "__main__":
    main()
