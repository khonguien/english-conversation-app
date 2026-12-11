# -*- coding: utf-8 -*-
"""Generate Interview.pptx presentation with vivid Irasutoya illustrations.

Features:
- Standard 16:9 widescreen layout (13.333" x 7.5").
- 12 Hero Card Vocabulary slides (1 word per slide) with high-res Irasutoya PNGs on the left,
  phonetics, collocations, and contextual examples on the right (min font size 14pt).
- 6 Dynamic Character Scene Dialogue slides (3 Scenarios split into 2 scenes each) featuring
  turn-by-turn Irasutoya character avatars directly adjacent to speech bubbles (HR left, Candidate right).
- 6 Dedicated Full Script Review slides (3 Full English + 3 Full Vietnamese) for continuous shadowing.
- STAR Crisis Formula, 25 Reflex Phrases for Experienced Candidates, Strategic Reverse Questions.
- Defensive file lock handling: auto-fallback to Interview_v2.pptx if Interview.pptx is locked.
- Synchronized with Single Source of Truth: scripts/data_interview.py.
"""

import os
import sys
from irasutoya_deck_engine import (
    add_cover_slide,
    add_hero_vocab_slide,
    build_standard_scenario,
    create_deck,
    save_deck,
)
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_SHAPE
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
CACHE_DIR = os.path.join(SCRIPT_DIR, "cached_images", "irasutoya")
OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Interview.pptx")
FALLBACK_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Interview_v2.pptx")

sys.path.append(os.path.join(PROJECT_DIR, "scripts"))
from data_interview import INTERVIEW_DATA

# Typography & Color Palette (Executive Corporate & Logistics)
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
COLOR_EMERALD = RGBColor(16, 185, 129)      # #10B981

# Speech Bubble Themes
BUBBLE_AI_BG = RGBColor(238, 246, 255)      # #EEF6FF
BUBBLE_AI_LINE = RGBColor(96, 165, 250)     # #60A5FA
BUBBLE_USER_BG = RGBColor(254, 249, 238)    # #FEF9EE
BUBBLE_USER_LINE = RGBColor(245, 158, 11)   # #F59E0B

def get_asset(filename):
    """Retrieve asset path from local cache or fallback."""
    path = os.path.join(CACHE_DIR, filename)
    if os.path.exists(path):
        return path
    
    # Fallback mappings for specific missing assets
    fallbacks = {
        "vocab_discrepancy.png": "vocab_amendment_fee.png",
        "char_interviewer_hr.png": "char_career_lead.png",
        "char_candidate_experienced.png": "char_office_man_a.png",
    }
    fb_name = fallbacks.get(filename)
    if fb_name:
        fb_path = os.path.join(CACHE_DIR, fb_name)
        if os.path.exists(fb_path):
            return fb_path
            
    # Generic character fallback
    if "char_" in filename:
        for fb in ["char_office_man_a.png", "char_career_lead.png"]:
            fb_path = os.path.join(CACHE_DIR, fb)
            if os.path.exists(fb_path):
                return fb_path
    return None

def create_deck():
    """Create 16:9 widescreen presentation canvas."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    return prs

def add_header(slide, title_text, category_badge="", subtitle_text=""):
    """Standard aesthetic header banner for 16:9 slides."""
    header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(0.95))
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
        p_sub.space_before = Pt(2)
        run_sub = p_sub.add_run()
        run_sub.text = subtitle_text
        run_sub.font.name = FONT_BODY
        run_sub.font.size = Pt(12)
        run_sub.font.color.rgb = COLOR_TEXT_MUTED

# ==============================================================================
# 1. COVER SLIDE
# ==============================================================================
def add_cover_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Left decorative card
    left_card = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE,
        Inches(0.8), Inches(0.8), Inches(5.0), Inches(5.9)
    )
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)
    
    char_img = get_asset("char_interviewer_hr.png") or get_asset("char_career_lead.png")
    if char_img:
        slide.shapes.add_picture(char_img, Inches(1.3), Inches(1.2), width=Inches(4.0))
        
    tag_box = slide.shapes.add_textbox(Inches(1.0), Inches(5.85), Inches(4.6), Inches(0.7))
    tf_tag = tag_box.text_frame
    tf_tag.word_wrap = True
    p_tag = tf_tag.paragraphs[0]
    p_tag.alignment = PP_ALIGN.CENTER
    r_tag = p_tag.add_run()
    r_tag.text = "LOGISTICS & FORWARDING INTERVIEW SERIES\nEnglish in Conservation Curriculum 2026"
    r_tag.font.name = FONT_BODY
    r_tag.font.size = Pt(11)
    r_tag.font.bold = True
    r_tag.font.color.rgb = COLOR_TEXT_MUTED

    # Right Content Card
    right_card = slide.shapes.add_textbox(Inches(6.2), Inches(0.9), Inches(6.3), Inches(5.7))
    tf = right_card.text_frame
    tf.word_wrap = True
    
    # Series Pill
    p0 = tf.paragraphs[0]
    r0 = p0.add_run()
    r0.text = "CURRICULUM 2026 • PHỎNG VẤN CHUYÊN VIÊN KINH NGHIỆM"
    r0.font.name = FONT_HEADING
    r0.font.size = Pt(12)
    r0.font.bold = True
    r0.font.color.rgb = COLOR_AMBER_ACCENT
    
    # Main Title
    p1 = tf.add_paragraph()
    p1.space_before = Pt(8)
    r1 = p1.add_run()
    r1.text = "Job Interview 🎯\nCS Docs & Forwarding"
    r1.font.name = FONT_HEADING
    r1.font.size = Pt(32)
    r1.font.bold = True
    r1.font.color.rgb = COLOR_NAVY_PRIMARY

    # Subtitle
    p2 = tf.add_paragraph()
    p2.space_before = Pt(6)
    r2 = p2.add_run()
    r2.text = "Tiếng Anh Phỏng Vấn Chuyên Sâu Vị Trí CS Chứng Từ Logistics\nMinh họa trực quan phong cách Irasutoya (Chuẩn Widescreen 16:9)"
    r2.font.name = FONT_BODY
    r2.font.size = Pt(15)
    r2.font.color.rgb = COLOR_NAVY_DARK

    # Highlights
    p3 = tf.add_paragraph()
    p3.space_before = Pt(16)
    highlights = [
        "✨ 12 Thẻ Từ Vựng Hero Card kèm hình minh họa Irasutoya (1 từ / 1 slide)",
        "💬 3 Kịch Bản Phỏng Vấn Thực Chiến (6 Phân Cảnh + 6 Full Script Review)",
        "🛡️ Phương Pháp STAR Đỉnh Cao Xử Lý Sự Cố Chứng Từ & Áp Lực Hãng Tàu",
        "🎯 25 Mẫu Câu Phản Xạ Đắt Giá & Bộ Câu Hỏi Chiến Lược Đặt Ngược Lại Cho HR"
    ]
    for h in highlights:
        ph = tf.add_paragraph()
        ph.space_before = Pt(5)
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
            "desc": "• Năng lực & Vận tải: track record, competency, freight forwarding\n• Chứng từ & Giữ khách: Bill of Lading, booking confirmation, customer retention\n• Sự cố & Chi phí: discrepancy, amendment fee, demurrage & detention\n• Sự nghiệp & Văn hóa: career advancement, cultural alignment, KPI",
            "color": COLOR_NAVY_PRIMARY,
            "badge": "12 Slides Trực Quan"
        },
        {
            "num": "02",
            "title": "REAL-LIFE CONVERSATIONS",
            "title_vi": "3 Kịch Bản Phỏng Vấn Đối Đáp Sinh Động",
            "desc": "• Kịch bản 1: Pitching kinh nghiệm 150 TEUs/tuần & quy trình đối chiếu kép (2 cảnh + 2 Full Script)\n• Kịch bản 2: Xử lý sự cố sai manifest hàng lạnh cận giờ SI cut-off (2 cảnh + 2 Full Script)\n• Kịch bản 3: Lý do chuyển việc tinh tế, hòa nhập văn hóa & hỏi HR (2 cảnh + 2 Full Script)",
            "color": COLOR_AMBER_ACCENT,
            "badge": "6 Cảnh + 6 Slide Full"
        },
        {
            "num": "03",
            "title": "STAR METHOD & REFLEX DRILL",
            "title_vi": "Mô Hình STAR & 25 Câu Phản Xạ Phỏng Vấn",
            "desc": "• Công thức 4 bước STAR: Bối cảnh, Thử thách ngàn cân, Hành động trực tiếp, Kết quả số liệu\n• 25 Mẫu câu phản xạ chuyên nghiệp: Pitching, Leo thang sự cố, Chuyển việc, Fillers\n• Rèn luyện phong thái bản lĩnh của chuyên viên đã có kinh nghiệm thực tế.",
            "color": COLOR_NAVY_LIGHT,
            "badge": "Phản Xạ Tức Thì"
        },
        {
            "num": "04",
            "title": "REVERSE INQUIRIES & MASTERY",
            "title_vi": "Bộ Câu Hỏi Chiến Lược Cho HR & Tổng Kết",
            "desc": "• Bộ câu hỏi sắc sảo đặt ngược lại cho Senior HR: Tiêu chuẩn xuất sắc 6 tháng, văn hóa phối hợp\n• 4 Nguyên tắc vàng đảm bảo đậu phỏng vấn vòng 1 ngành Forwarding\n• Phòng thực chiến tự do Free Talk AI & thẻ học Quizlet đồng bộ.",
            "color": COLOR_EMERALD,
            "badge": "Kỹ Năng Đời Thực"
        }
    ]
    
    positions = [
        (Inches(0.8), Inches(1.5)),
        (Inches(6.8), Inches(1.5)),
        (Inches(0.8), Inches(4.3)),
        (Inches(6.8), Inches(4.3))
    ]
    
    for i, data in enumerate(cards_data):
        left, top = positions[i]
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(5.7), Inches(2.65))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1.5)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.2)
        tf.margin_top = Inches(0.12)
        tf.margin_bottom = Inches(0.12)
        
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
        p_vi.space_before = Pt(2)
        r_vi = p_vi.add_run()
        r_vi.text = data["title_vi"]
        r_vi.font.name = FONT_BODY
        r_vi.font.size = Pt(13)
        r_vi.font.bold = True
        r_vi.font.color.rgb = COLOR_NAVY_PRIMARY
        
        p_desc = tf.add_paragraph()
        p_desc.space_before = Pt(3)
        r_desc = p_desc.add_run()
        r_desc.text = data["desc"]
        r_desc.font.name = FONT_BODY
        r_desc.font.size = Pt(13)
        r_desc.font.color.rgb = COLOR_NAVY_DARK

# ==============================================================================
# 3. HERO CARD VOCABULARY SLIDES (1 Word / Slide, min 14pt)
# ==============================================================================
def add_hero_vocab_slide(prs, vocab_data, img_filename, badge="TỪ VỰNG TRỌNG TÂM"):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    add_header(slide, f"{vocab_data['word'].upper()}", badge, "Từ vựng cốt lõi Phỏng vấn CS Docs & Logistics")
    
    # Left Hero Image Card
    left_card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(4.8), Inches(5.3))
    left_card.fill.solid()
    left_card.fill.fore_color.rgb = COLOR_CARD_BG
    left_card.line.color.rgb = COLOR_CARD_BORDER
    left_card.line.width = Pt(1.5)
    
    img_path = get_asset(img_filename)
    if img_path:
        slide.shapes.add_picture(img_path, Inches(1.3), Inches(1.8), width=Inches(3.8))
        
    caption_box = slide.shapes.add_textbox(Inches(1.0), Inches(5.95), Inches(4.4), Inches(0.65))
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
    r_word.font.size = Pt(26)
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
    p_m.space_before = Pt(10)
    r_m_tag = p_m.add_run()
    r_m_tag.text = "Ý nghĩa: "
    r_m_tag.font.name = FONT_HEADING
    r_m_tag.font.size = Pt(14)
    r_m_tag.font.bold = True
    r_m_tag.font.color.rgb = COLOR_NAVY_DARK
    
    r_m_val = p_m.add_run()
    r_m_val.text = f"{vocab_data['meaningVi']}"
    r_m_val.font.name = FONT_HEADING
    r_m_val.font.size = Pt(15)
    r_m_val.font.bold = True
    r_m_val.font.color.rgb = COLOR_VI_SUBTITLE

    # 4. Collocations
    if vocab_data.get("collocations"):
        p_c_tag = tf.add_paragraph()
        p_c_tag.space_before = Pt(10)
        r_c_tag = p_c_tag.add_run()
        r_c_tag.text = "Cụm từ thực chiến (Collocations):"
        r_c_tag.font.name = FONT_HEADING
        r_c_tag.font.size = Pt(14)
        r_c_tag.font.bold = True
        r_c_tag.font.color.rgb = COLOR_NAVY_DARK
        
        for c in vocab_data["collocations"][:3]:
            p_c = tf.add_paragraph()
            p_c.space_before = Pt(2)
            r_dot = p_c.add_run()
            r_dot.text = "• "
            r_dot.font.name = FONT_BODY
            r_dot.font.size = Pt(14)
            r_dot.font.bold = True
            r_dot.font.color.rgb = COLOR_AMBER_ACCENT
            
            r_c_val = p_c.add_run()
            r_c_val.text = c
            r_c_val.font.name = FONT_BODY
            r_c_val.font.size = Pt(14)
            r_c_val.font.color.rgb = COLOR_NAVY_DARK

    # 5. Example Sentence
    p_ex_tag = tf.add_paragraph()
    p_ex_tag.space_before = Pt(10)
    r_ex_tag = p_ex_tag.add_run()
    r_ex_tag.text = "Ví dụ ngữ cảnh (Contextual Example):"
    r_ex_tag.font.name = FONT_HEADING
    r_ex_tag.font.size = Pt(14)
    r_ex_tag.font.bold = True
    r_ex_tag.font.color.rgb = COLOR_NAVY_DARK
    
    p_ex_en = tf.add_paragraph()
    p_ex_en.space_before = Pt(2)
    r_en = p_ex_en.add_run()
    r_en.text = f"\"{vocab_data['exampleEn']}\""
    r_en.font.name = FONT_BODY
    r_en.font.size = Pt(14)
    r_en.font.bold = True
    r_en.font.color.rgb = COLOR_NAVY_PRIMARY
    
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
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    badge = f"HỘI THOẠI {scene_meta['scenario_num']} • PHÂN CẢNH {scene_meta['scene_num']}/{scene_meta['total_scenes']}"
    add_header(slide, scene_meta["title"], badge, scene_meta["situation"])
    
    num_turns = len(dialogue_turns)
    
    if num_turns == 2:
        top_positions = [Inches(1.5), Inches(4.15)]
        avatar_w = Inches(1.45)
        bubble_h = Inches(2.45)
        bubble_w = Inches(10.0)
    elif num_turns == 3:
        top_positions = [Inches(1.5), Inches(3.35), Inches(5.2)]
        avatar_w = Inches(1.3)
        bubble_h = Inches(1.6)
        bubble_w = Inches(9.8)
    else: # 4 turns fallback
        top_positions = [Inches(1.4), Inches(2.8), Inches(4.2), Inches(5.6)]
        avatar_w = Inches(1.05)
        bubble_h = Inches(1.25)
        bubble_w = Inches(10.1)

    for i, turn in enumerate(dialogue_turns):
        top_pos = top_positions[i]
        is_left_speaker = (turn["speaker"] == "ai" or "Clara" in turn["roleName"])
        
        if is_left_speaker:
            # 1. Left Avatar
            avatar_path = get_asset(left_char_info["img"])
            if avatar_path:
                slide.shapes.add_picture(avatar_path, Inches(0.8), top_pos + Inches(0.1), width=avatar_w)
                
            # 2. Left Speech Bubble (Soft Blue)
            bubble_left = Inches(0.8) + avatar_w + Inches(0.25)
            bubble = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, bubble_left, top_pos, bubble_w, bubble_h)
            bubble.fill.solid()
            bubble.fill.fore_color.rgb = BUBBLE_AI_BG
            bubble.line.color.rgb = BUBBLE_AI_LINE
            bubble.line.width = Pt(1.5)
            bubble.adjustments[0] = -0.06  # Pointer points to Left avatar
            bubble.adjustments[1] = 0.35   # Height level with character face
            bubble.adjustments[2] = 0.12   # Corner roundness
            
            prefix = f"👩‍💼 {turn['roleName']}:"
            prefix_col = COLOR_NAVY_PRIMARY
        else:
            # 1. Right Speech Bubble (Soft Warm Amber)
            bubble_left = Inches(0.8)
            bubble = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGULAR_CALLOUT, bubble_left, top_pos, bubble_w, bubble_h)
            bubble.fill.solid()
            bubble.fill.fore_color.rgb = BUBBLE_USER_BG
            bubble.line.color.rgb = BUBBLE_USER_LINE
            bubble.line.width = Pt(1.5)
            bubble.adjustments[0] = 1.06   # Pointer points to Right avatar
            bubble.adjustments[1] = 0.35   # Height level with character face
            bubble.adjustments[2] = 0.12   # Corner roundness
            
            # 2. Right Avatar
            avatar_path = get_asset(right_char_info["img"])
            if avatar_path:
                avatar_left = bubble_left + bubble_w + Inches(0.25)
                slide.shapes.add_picture(avatar_path, avatar_left, top_pos + Inches(0.1), width=avatar_w)
                
            prefix = f"👤 {turn['roleName']}:"
            prefix_col = COLOR_AMBER_ACCENT
            
        tf = bubble.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.25)
        tf.margin_top = Inches(0.12)
        tf.margin_bottom = Inches(0.08)
        
        # Speaker Label
        p_spk = tf.paragraphs[0]
        r_spk = p_spk.add_run()
        r_spk.text = prefix
        r_spk.font.name = FONT_HEADING
        r_spk.font.size = Pt(14)
        r_spk.font.bold = True
        r_spk.font.color.rgb = prefix_col
        
        # English text
        p_en = tf.add_paragraph()
        p_en.space_before = Pt(3)
        r_en = p_en.add_run()
        r_en.text = turn["textEn"]
        r_en.font.name = FONT_BODY
        r_en.font.size = Pt(14)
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
        r_vi.font.color.rgb = COLOR_VI_SUBTITLE if is_left_speaker else RGBColor(180, 83, 9)

# ==============================================================================
# 5. FULL SCRIPT REVIEW SLIDES (English & Vietnamese)
# ==============================================================================
def add_full_script_slide(prs, scenario_title, scenario_num, turns, is_vietnamese=False):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    if not is_vietnamese:
        badge = f"HỘI THOẠI {scenario_num} • TOÀN VĂN TIẾNG ANH (FULL SCRIPT)"
        title = f"FULL SCRIPT (ENGLISH) — {scenario_title.upper()}"
        subtitle = "Luyện đọc liền mạch, phát âm ngữ điệu (Shadowing & Fluency Practice)"
    else:
        badge = f"HỘI THOẠI {scenario_num} • BẢN DỊCH TIẾNG VIỆT ĐẦY ĐỦ"
        title = f"BẢN DỊCH TIẾNG VIỆT TOÀN VĂN — {scenario_title.upper()}"
        subtitle = "Đối chiếu ngữ nghĩa tự nhiên, phản xạ nhanh trong phỏng vấn thực tế"
        
    add_header(slide, title, badge, subtitle)
    
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.4), Inches(11.733), Inches(5.65))
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_CARD_BG
    card.line.color.rgb = COLOR_CARD_BORDER
    card.line.width = Pt(1.5)
    
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.15)
    tf.margin_bottom = Inches(0.15)
    
    space_val = 2 if len(turns) >= 6 else 4
    
    for i, t in enumerate(turns):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
            p.space_before = Pt(space_val)
            
        is_left_speaker = (t["speaker"] == "ai" or "Clara" in t["roleName"])
        
        # Speaker prefix run
        r_spk = p.add_run()
        prefix = f"[{t['roleName']}]: "
        r_spk.text = prefix
        r_spk.font.name = FONT_HEADING
        r_spk.font.size = Pt(14)
        r_spk.font.bold = True
        r_spk.font.color.rgb = COLOR_NAVY_PRIMARY if is_left_speaker else COLOR_AMBER_ACCENT
        
        # Text run
        r_txt = p.add_run()
        r_txt.text = t["textVi"] if is_vietnamese else t["textEn"]
        r_txt.font.name = FONT_BODY
        r_txt.font.size = Pt(13 if len(turns) >= 8 and is_vietnamese else 14)
        r_txt.font.color.rgb = COLOR_NAVY_DARK

# ==============================================================================
# 6. STARTER QUESTIONS & BEHAVIORAL DRILL SLIDE
# ==============================================================================
def add_starter_questions_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "STARTER INTERVIEW QUESTIONS & MODEL RESPONSES", "PHẦN 3 • CÂU HỎI KHỞI ĐỘNG", "Phản xạ câu hỏi phỏng vấn theo tâm thế chuyên viên CS Docs có kinh nghiệm")
    
    q_data_list = [
        {
            "num": 1,
            "question_en": "Tell me about your experience managing carrier cut-offs and documentation accuracy.",
            "question_vi": "Hãy chia sẻ về kinh nghiệm quản lý giờ cắt máng hãng tàu và độ chính xác chứng từ của bạn.",
            "answer_en": "Over three years, I've managed 150 TEUs weekly on Transpacific lanes, using a standardized dual-check checklist to maintain a 99.2% accuracy rate with virtually zero amendment fees.",
            "answer_vi": "Trong suốt 3 năm qua, tôi quản lý 150 TEU hàng tuần trên tuyến xuyên Thái Bình Dương, áp dụng quy trình kiểm tra kép chuẩn hóa để giữ vững độ chính xác 99,2% và hầu như không phát sinh phí phạt sửa chứng từ."
        },
        {
            "num": 2,
            "question_en": "How do you handle severe documentation discrepancies right before vessel closing?",
            "question_vi": "Bạn xử lý như thế nào khi có sai lệch chứng từ nghiêm trọng ngay sát giờ chốt sổ của tàu?",
            "answer_en": "I verify the hard figures directly with the shipper, immediately telephone the carrier's lead document supervisor, and submit highlighted revised drafts to secure emergency manifest approval before cut-off.",
            "answer_vi": "Tôi xác thực ngay số liệu gốc với chủ hàng, gọi điện thoại trực tiếp cho trưởng nhóm chứng từ của hãng tàu và gửi dự thảo highlight để xin duyệt manifest khẩn cấp kịp giờ cắt máng."
        }
    ]
    
    y_positions = [Inches(1.5), Inches(4.25)]
    
    for i, q in enumerate(q_data_list):
        top_pos = y_positions[i]
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), top_pos, Inches(11.733), Inches(2.55))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_WHITE
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1.5)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.3)
        tf.margin_top = Inches(0.2)
        tf.margin_bottom = Inches(0.2)
        
        # Question Title
        p0 = tf.paragraphs[0]
        r_q_num = p0.add_run()
        r_q_num.text = f"{q['num']}. {q['question_en']} "
        r_q_num.font.name = FONT_HEADING
        r_q_num.font.size = Pt(15)
        r_q_num.font.bold = True
        r_q_num.font.color.rgb = COLOR_NAVY_PRIMARY
        
        r_q_vi = p0.add_run()
        r_q_vi.text = f"({q['question_vi']})"
        r_q_vi.font.name = FONT_BODY
        r_q_vi.font.size = Pt(14)
        r_q_vi.font.italic = True
        r_q_vi.font.color.rgb = COLOR_AMBER_ACCENT
        
        # English Answer
        p_en = tf.add_paragraph()
        p_en.space_before = Pt(6)
        r_en_tag = p_en.add_run()
        r_en_tag.text = "• EN: "
        r_en_tag.font.name = FONT_HEADING
        r_en_tag.font.size = Pt(14)
        r_en_tag.font.bold = True
        r_en_tag.font.color.rgb = COLOR_NAVY_DARK
        
        r_en_val = p_en.add_run()
        r_en_val.text = f"\"{q['answer_en']}\""
        r_en_val.font.name = FONT_BODY
        r_en_val.font.size = Pt(14)
        r_en_val.font.color.rgb = COLOR_NAVY_DARK
        
        # Vietnamese Answer
        p_vi = tf.add_paragraph()
        p_vi.space_before = Pt(4)
        r_vi_tag = p_vi.add_run()
        r_vi_tag.text = "• VI: "
        r_vi_tag.font.name = FONT_HEADING
        r_vi_tag.font.size = Pt(14)
        r_vi_tag.font.bold = True
        r_vi_tag.font.color.rgb = COLOR_VI_SUBTITLE
        
        r_vi_val = p_vi.add_run()
        r_vi_val.text = f"\"{q['answer_vi']}\""
        r_vi_val.font.name = FONT_BODY
        r_vi_val.font.size = Pt(14)
        r_vi_val.font.italic = True
        r_vi_val.font.color.rgb = COLOR_NAVY_DARK

# ==============================================================================
# 7. STAR CRISIS METHOD FRAMEWORK SLIDE
# ==============================================================================
def add_star_method_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "THE STAR METHOD FOR CS DOCS INCIDENT ESCALATION", "PHẦN 3 • PHƯƠNG PHÁP STAR", "Cấu trúc 4 bước trả lời câu hỏi hành vi xử lý khủng hoảng ngàn cân treo sợi tóc")
    
    star_cards = [
        ("S - SITUATION", "Bối cảnh thực tế", "Nêu ngắn gọn thời điểm cao điểm, quy mô tuyến hàng (VD: 4 container 40' reefer xuất khẩu nông sản đi Mỹ), rủi ro sai lệch phát sinh.", COLOR_NAVY_PRIMARY),
        ("T - TASK", "Nhiệm vụ then chốt", "Làm rõ hậu quả thảm họa nếu trễ hạn: rớt tàu, hỏng hàng, khách mất đối tác, chịu hàng ngàn USD phí Demurrage/Detention.", COLOR_AMBER_ACCENT),
        ("A - ACTION", "Hành động trực tiếp", "Hành động dứt khoát: gọi hotline quản lý hãng tàu thay vì chờ email, đối chiếu số liệu VGM/SI gốc, gửi dự thảo highlight phần sửa.", COLOR_NAVY_LIGHT),
        ("R - RESULT", "Kết quả ấn tượng", "Kết quả định lượng: hãng tàu duyệt trước cut-off 15 phút, miễn phạt phí sửa chứng từ, hàng xuất đúng lịch, khách ký hợp đồng năm.", COLOR_EMERALD)
    ]
    
    positions = [
        (Inches(0.8), Inches(1.5)),
        (Inches(6.8), Inches(1.5)),
        (Inches(0.8), Inches(4.3)),
        (Inches(6.8), Inches(4.3))
    ]
    
    for i, (tag, tag_vi, desc, col) in enumerate(star_cards):
        left, top = positions[i]
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(5.7), Inches(2.6))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1.5)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        
        p0 = tf.paragraphs[0]
        r_tag = p0.add_run()
        r_tag.text = tag
        r_tag.font.name = FONT_HEADING
        r_tag.font.size = Pt(16)
        r_tag.font.bold = True
        r_tag.font.color.rgb = col
        
        p1 = tf.add_paragraph()
        p1.space_before = Pt(2)
        r_vi = p1.add_run()
        r_vi.text = tag_vi
        r_vi.font.name = FONT_BODY
        r_vi.font.size = Pt(14)
        r_vi.font.bold = True
        r_vi.font.color.rgb = COLOR_NAVY_DARK
        
        p2 = tf.add_paragraph()
        p2.space_before = Pt(6)
        r_desc = p2.add_run()
        r_desc.text = desc
        r_desc.font.name = FONT_BODY
        r_desc.font.size = Pt(14)
        r_desc.font.color.rgb = COLOR_NAVY_DARK

# ==============================================================================
# 8. 25 ESSENTIAL REFLEX PHRASES SLIDES
# ==============================================================================
def add_reflex_phrases_slide(prs, phrases_list, part_num, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, f"25 MẪU CÂU GIAO TIẾP PHẢN XẠ ({part_num}/2)", "PHẦN 3 • REFLEX EXPRESSIONS", subtitle)
    
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.733), Inches(5.4))
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_CARD_BG
    card.line.color.rgb = COLOR_CARD_BORDER
    card.line.width = Pt(1.5)
    
    tf = card.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = Inches(0.35)
    tf.margin_top = Inches(0.18)
    tf.margin_bottom = Inches(0.18)
    
    for i, phrase in enumerate(phrases_list):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
            p.space_before = Pt(3)
            
        r_num = p.add_run()
        r_num.text = f"{phrase['num']}. "
        r_num.font.name = FONT_HEADING
        r_num.font.size = Pt(14)
        r_num.font.bold = True
        r_num.font.color.rgb = COLOR_AMBER_ACCENT
        
        r_en = p.add_run()
        r_en.text = phrase['en'] + " "
        r_en.font.name = FONT_BODY
        r_en.font.size = Pt(14)
        r_en.font.bold = True
        r_en.font.color.rgb = COLOR_NAVY_PRIMARY
        
        r_vi = p.add_run()
        r_vi.text = f"({phrase['vi']})"
        r_vi.font.name = FONT_BODY
        r_vi.font.size = Pt(13)
        r_vi.font.italic = True
        r_vi.font.color.rgb = COLOR_NAVY_DARK

# ==============================================================================
# 9. REVERSE INQUIRIES & CLOSING MASTERY SLIDE
# ==============================================================================
def add_reverse_inquiries_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "STRATEGIC REVERSE QUESTIONS FOR SENIOR HR", "PHẦN 4 • ĐẶT CÂU HỎI CHIẾN LƯỢC", "Cách ghi điểm tuyệt đối khi HR mở lời: 'Do you have any questions for us?'")
    
    questions = [
        {
            "tag": "1. Tiêu chí xuất sắc 6 tháng đầu:",
            "en": "\"What specific milestones or qualities would define someone who truly excels in this role during their first six months?\"",
            "vi": "(Những cột mốc hoặc phẩm chất cụ thể nào sẽ định nghĩa một người thật sự xuất sắc ở vị trí này trong 6 tháng đầu?)",
            "why": "→ Thể hiện tư duy hướng đến kết quả và mong muốn gắn bó lâu dài."
        },
        {
            "tag": "2. Phối hợp liên phòng ban:",
            "en": "\"How does the CS Documentation department collaborate with sales and pricing during high-volume peak seasons?\"",
            "vi": "(Phòng CS Chứng từ phối hợp như thế nào với đội sales và pricing trong mùa cao điểm hàng hóa dồn dập?)",
            "why": "→ Chứng minh tầm nhìn bao quát và tinh thần giải quyết xung đột trước khi xảy ra."
        },
        {
            "tag": "3. Chuyển đổi số & Tự động hóa TMS:",
            "en": "\"What digital platforms or automation tools is your forwarding network currently implementing to streamline manifest filing?\"",
            "vi": "(Quý công ty hiện đang ứng dụng nền tảng số hoặc công cụ tự động hóa nào để đẩy nhanh việc nộp manifest?)",
            "why": "→ Khẳng định khao khát tối ưu hóa quy trình làm việc bằng công nghệ hiện đại."
        }
    ]
    
    y_pos = [Inches(1.5), Inches(3.3), Inches(5.1)]
    for i, q in enumerate(questions):
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y_pos[i], Inches(11.733), Inches(1.65))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_WHITE
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1.5)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = Inches(0.3)
        tf.margin_top = Inches(0.12)
        tf.margin_bottom = Inches(0.12)
        
        p0 = tf.paragraphs[0]
        r_tag = p0.add_run()
        r_tag.text = q["tag"] + "  "
        r_tag.font.name = FONT_HEADING
        r_tag.font.size = Pt(14)
        r_tag.font.bold = True
        r_tag.font.color.rgb = COLOR_AMBER_ACCENT
        
        r_en = p0.add_run()
        r_en.text = q["en"]
        r_en.font.name = FONT_BODY
        r_en.font.size = Pt(14)
        r_en.font.bold = True
        r_en.font.color.rgb = COLOR_NAVY_PRIMARY
        
        p1 = tf.add_paragraph()
        p1.space_before = Pt(2)
        r_vi = p1.add_run()
        r_vi.text = q["vi"] + "  "
        r_vi.font.name = FONT_BODY
        r_vi.font.size = Pt(13)
        r_vi.font.italic = True
        r_vi.font.color.rgb = COLOR_VI_SUBTITLE
        
        r_why = p1.add_run()
        r_why.text = q["why"]
        r_why.font.name = FONT_BODY
        r_why.font.size = Pt(13)
        r_why.font.bold = True
        r_why.font.color.rgb = COLOR_EMERALD

# ==============================================================================
# 10. SUMMARY SLIDE
# ==============================================================================
def add_summary_slide(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_header(slide, "GOLDEN RULES FOR CS DOCS INTERVIEW SUCCESS", "TỔNG KẾT BÀI HỌC", "4 Nguyên tắc vàng đảm bảo trúng tuyển vị trí chuyên viên CS Docs có kinh nghiệm")
    
    rules = [
        {
            "num": "01",
            "title": "CON SỐ NÓI THAY LỜI NÓI (QUANTIFIABLE METRICS)",
            "desc": "Luôn gắn câu trả lời với dữ liệu cụ thể: 150 TEUs/tuần, 99.2% độ chính xác chứng từ, giải quyết sự cố 15 phút trước giờ cut-off.",
            "color": COLOR_NAVY_PRIMARY
        },
        {
            "num": "02",
            "title": "TINH THẦN CHỦ ĐỘNG (PROACTIVE OWNERSHIP)",
            "desc": "Thể hiện phản xạ giải quyết vấn đề trực tiếp: gọi điện thoại cho trưởng nhóm hãng tàu thay vì ngồi chờ email khi giờ cut-off cận kề.",
            "color": COLOR_AMBER_ACCENT
        },
        {
            "num": "03",
            "title": "CHUYỂN DỊCH TÍCH CỰC (POSITIVE CAREER TRANSITION)",
            "desc": "Tuyệt đối không chê bai sếp hay công ty cũ. Chuyển hóa lý do nhảy việc thành khát vọng vươn tầm các tài khoản doanh nghiệp đa quốc gia.",
            "color": COLOR_NAVY_LIGHT
        },
        {
            "num": "04",
            "title": "ĐẶT CÂU HỎI CÓ CHIỀU SÂU (STRATEGIC REVERSE QUESTIONS)",
            "desc": "Hỏi về tiêu chí đánh giá xuất sắc trong 6 tháng đầu và sự phối hợp giữa CS với Sales để chứng minh tâm thế đồng hành phụng sự.",
            "color": COLOR_EMERALD
        }
    ]
    
    positions = [
        (Inches(0.8), Inches(1.6)),
        (Inches(6.8), Inches(1.6)),
        (Inches(0.8), Inches(4.4)),
        (Inches(6.8), Inches(4.4))
    ]
    
    for i, data in enumerate(rules):
        left, top = positions[i]
        card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(5.7), Inches(2.55))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = COLOR_CARD_BORDER
        card.line.width = Pt(1.5)
        
        tf = card.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.2)
        
        p0 = tf.paragraphs[0]
        r_num = p0.add_run()
        r_num.text = f"NGUYÊN TẮC {data['num']} • "
        r_num.font.name = FONT_HEADING
        r_num.font.size = Pt(12)
        r_num.font.bold = True
        r_num.font.color.rgb = data["color"]
        
        r_title = p0.add_run()
        r_title.text = data["title"]
        r_title.font.name = FONT_HEADING
        r_title.font.size = Pt(13)
        r_title.font.bold = True
        r_title.font.color.rgb = COLOR_NAVY_DARK
        
        p1 = tf.add_paragraph()
        p1.space_before = Pt(8)
        r_desc = p1.add_run()
        r_desc.text = data["desc"]
        r_desc.font.name = FONT_BODY
        r_desc.font.size = Pt(14)
        r_desc.font.color.rgb = COLOR_NAVY_DARK

# ==============================================================================
# MAIN DECK BUILDER
# ==============================================================================
def main():
    from irasutoya_deck_engine import (
        add_cover_slide,
        add_hero_vocab_slide,
        build_standard_scenario,
        create_deck,
        save_deck,
    )
    print("=== Generating Editorial Courseware v2 Interview.pptx ===")
    prs = create_deck()
    add_cover_slide(prs, "Job Interview 🎯\nCS Docs & Forwarding", "LOGISTICS & FORWARDING INTERVIEW SERIES\nEnglish in Conservation Curriculum 2026", "char_interviewer_hr.png")

    all_vocabs = []
    for s in INTERVIEW_DATA["scenarios"]:
        for v in s.get("vocabulary", []):
            v_copy = dict(v)
            v_copy["category_vi"] = s.get("section", "Từ vựng Phỏng Vấn")
            all_vocabs.append(v_copy)

    vocab_img_map = {
        "track record": "vocab_track_record.png",
        "competency": "vocab_competency.png",
        "freight forwarding": "vocab_freight_forwarding.png",
        "Bill of Lading (B/L)": "vocab_bill_of_lading.png",
        "booking confirmation": "vocab_booking_confirmation.png",
        "customer retention": "vocab_customer_retention.png",
        "discrepancy": "vocab_amendment_fee.png",
        "amendment fee": "vocab_amendment_fee.png",
        "demurrage and detention (D&D)": "vocab_demurrage_detention.png",
        "career advancement": "vocab_career_advancement.png",
        "cultural alignment": "vocab_cultural_alignment.png",
        "key performance indicator (KPI)": "vocab_kpi.png",
    }
    for idx, v in enumerate(all_vocabs, start=1):
        add_hero_vocab_slide(prs, idx, len(all_vocabs), v, vocab_img_map.get(v["word"], "vocab_track_record.png"), "Từ vựng Phỏng Vấn Logistics")

    left_char = {"role": "Ms. Clara Vance", "img": "char_interviewer_hr.png"}
    right_char = {"role": "Alex", "img": "char_candidate_experienced.png"}

    scenarios_to_render = [s for s in INTERVIEW_DATA["scenarios"] if not s.get("isFreeTalk")]
    for s_idx, s in enumerate(scenarios_to_render, 1):
        dialogue = s.get("sampleDialogue", [])
        turn_chunks = [dialogue[i:i+2] for i in range(0, len(dialogue), 2)]
        sit = s["situation"][:120] + "..." if len(s["situation"]) > 120 else s["situation"]
        scene_specs = [(f"{s['titleEn']} — Cảnh {c_idx}", sit, chunk) for c_idx, chunk in enumerate(turn_chunks, 1)]
        build_standard_scenario(prs, s, f"{s_idx:02d}", left_char, right_char, scene_specs, tag_suffix="INTERVIEW")

    add_starter_questions_slide(prs)
    add_star_method_slide(prs)

    phrases_part1 = [
        {"num": 1, "en": "I have over three years of dedicated experience in ocean freight customer service.", "vi": "Tôi có hơn 3 năm kinh nghiệm chuyên sâu về CS vận tải đường biển."},
        {"num": 2, "en": "My primary expertise centers on Transpacific and European trade lanes.", "vi": "Chuyên môn chính của tôi tập trung vào tuyến xuyên Thái Bình Dương và Châu Âu."},
        {"num": 3, "en": "On average, I manage a steady volume of 150 TEUs weekly with a 99% accuracy rate.", "vi": "Tôi quản lý đều đặn 150 TEU mỗi tuần và duy trì tỷ lệ chính xác 99%."},
        {"num": 4, "en": "I take proactive ownership of the entire shipment lifecycle from booking to delivery.", "vi": "Tôi chủ động làm chủ toàn bộ vòng đời lô hàng từ lúc booking đến giao hàng."},
        {"num": 5, "en": "I'm highly proficient in issuing House Bills of Lading and filing manifests.", "vi": "Tôi rất thành thạo việc phát hành House B/L và truyền dữ liệu manifest."},
        {"num": 6, "en": "When a discrepancy arises, my first instinct is to verify hard data with the shipper.", "vi": "Khi có sai lệch, phản xạ đầu tiên của tôi là xác thực ngay số liệu gốc."},
        {"num": 7, "en": "I escalated the issue to the carrier's lead supervisor via phone directly.", "vi": "Tôi lập tức thúc đẩy vấn đề với trưởng nhóm hãng tàu qua điện thoại."},
        {"num": 8, "en": "We pushed through an urgent B/L amendment just minutes before the manifest lock.", "vi": "Chúng tôi kịp sửa B/L khẩn cấp chỉ vài phút trước khi cổng manifest bị khóa."},
        {"num": 9, "en": "I successfully negotiated with the carrier to waive the late amendment fee.", "vi": "Tôi đã đàm phán thành công để hãng tàu miễn phí phạt sửa chứng từ muộn."},
        {"num": 10, "en": "My priority under pressure is mitigating client risk and preventing cargo roll-over.", "vi": "Ưu tiên của tôi dưới áp lực là giảm rủi ro và ngăn rớt hàng bằng mọi giá."}
    ]
    phrases_part2 = [
        {"num": 11, "en": "I'm truly grateful for the foundational skills I developed at my previous company.", "vi": "Tôi thật sự biết ơn những kỹ năng nền tảng đã tích lũy ở công ty cũ."},
        {"num": 12, "en": "I've reached a ceiling in domestic cargo and want to step up to global accounts.", "vi": "Tôi muốn nâng tầm từ hàng forwarder nội địa lên các tài khoản toàn cầu."},
        {"num": 13, "en": "I'm looking for a dynamic culture that embraces digital freight forwarding and TMS.", "vi": "Tôi tìm kiếm môi trường đề cao chuyển đổi số logistics và hệ thống TMS."},
        {"num": 14, "en": "This move represents a deliberate step toward broadening my supply chain skills.", "vi": "Bước chuyển này là nỗ lực có chủ đích nhằm mở rộng năng lực chuỗi cung ứng."},
        {"num": 15, "en": "I want to contribute my operational discipline to an expansive worldwide network.", "vi": "Tôi muốn đóng góp tính kỷ luật vận hành cho mạng lưới toàn cầu của công ty."},
        {"num": 16, "en": "What key qualities define someone who truly excels in this role in 6 months?", "vi": "Những phẩm chất nào định nghĩa người xuất sắc ở vị trí này trong 6 tháng đầu?"},
        {"num": 17, "en": "How does the CS team interact with sales and pricing during peak seasons?", "vi": "Đội CS phối hợp như thế nào với sales và pricing trong mùa cao điểm?"},
        {"num": 18, "en": "What digital platforms does your department rely on for document automation?", "vi": "Bộ phận của quý công ty hiện đang dùng hệ thống nào để tự động hóa chứng từ?"},
        {"num": 19, "en": "That's a very insightful question. Allow me a brief moment to structure my thoughts.", "vi": "Câu hỏi rất sâu sắc. Cho phép tôi vài giây để sắp xếp lại suy nghĩ."},
        {"num": 20, "en": "Thank you for your valuable time today; I'm excited about joining your team.", "vi": "Cảm ơn chị vì thời gian hôm nay; tôi rất hào hứng với cơ hội gia nhập đội ngũ."}
    ]
    add_reflex_phrases_slide(prs, phrases_part1, 1, "Mẫu câu khẳng định năng lực & giải quyết sự cố khẩn cấp")
    add_reflex_phrases_slide(prs, phrases_part2, 2, "Mẫu câu chuyển việc tích cực & câu hỏi chiến lược cho HR")
    add_reverse_inquiries_slide(prs)
    add_summary_slide(prs)

    return save_deck(prs, OUTPUT_PATH, FALLBACK_PATH)

if __name__ == "__main__":
    main()
