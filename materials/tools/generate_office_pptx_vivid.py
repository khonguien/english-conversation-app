# -*- coding: utf-8 -*-
"""Generate Office.pptx presentation using shared Editorial Courseware v2 engine."""

import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.extend([SCRIPT_DIR, os.path.join(PROJECT_DIR, "scripts")])

from data_office import OFFICE_DATA
from irasutoya_deck_engine import (
    add_cover_slide,
    add_hero_vocab_slide,
    build_standard_scenario,
    create_deck,
    save_deck,
)

OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Office.pptx")
FALLBACK_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Office_v2.pptx")

VOCAB_IMG_MAP = {
    "reschedule": "office_vocab_calendar.png",
    "postpone": "office_vocab_calendar.png",
    "available": "office_vocab_calendar.png",
    "confirm": "office_vocab_calendar.png",
    "appointment": "office_vocab_calendar.png",
    "conference room": "office_vocab_meeting.png",
    "attendee": "office_vocab_meeting.png",
    "projector": "office_vocab_projector.png",
    "agenda": "office_vocab_agenda.png",
    "photocopier": "office_vocab_copier.png",
    "out of order": "office_vocab_copier.png",
    "paper jam": "office_vocab_copier.png",
    "technician": "office_vocab_technician.png",
    "ink cartridge": "office_vocab_ink.png",
    "office supplies": "office_vocab_supplies.png",
    "place an order": "office_vocab_order.png",
    "take a message": "office_vocab_memo.png",
    "extension": "office_vocab_phone.png",
    "put you through": "office_vocab_phone.png",
    "call back": "office_vocab_phone.png",
    "hold the line": "office_vocab_hold.png",
}


def main():
    print("Creating Editorial Courseware v2 presentation for Office Operations...")
    prs = create_deck()
    add_cover_slide(prs, "Office Operations 🏢", "OFFICE ENGLISH • TOEIC 2026", "office_deco_office.png")

    all_vocab = []
    for scen in OFFICE_DATA["scenarios"]:
        if scen["order"] in (1, 2, 3):
            for v in scen.get("vocabulary", []):
                v_copy = dict(v)
                v_copy["category_vi"] = scen["section"]
                all_vocab.append(v_copy)

    for idx, v in enumerate(all_vocab, start=1):
        add_hero_vocab_slide(prs, idx, len(all_vocab), v, VOCAB_IMG_MAP.get(v["word"], "office_deco_office.png"), "Từ vựng trọng tâm Vận Hành Văn Phòng")

    char_manager = {"img": "office_char_manager.png", "role": "Office Manager"}
    char_employee = {"img": "office_char_employee.png", "role": "Employee"}
    char_admin = {"img": "office_char_admin.png", "role": "Admin Staff"}
    char_caller = {"img": "office_char_caller.png", "role": "Caller"}
    char_receptionist = {"img": "office_char_receptionist.png", "role": "Receptionist"}

    scen1 = OFFICE_DATA["scenarios"][1]
    t1 = scen1["sampleDialogue"]
    build_standard_scenario(prs, scen1, "01", char_manager, char_employee, [
        ("Meeting: Đề Xuất Dời Lịch Họp Dự Án", "Nhân viên báo hai thành viên bị ốm và xin dời lịch họp sang sáng mai.", t1[0:2]),
        ("Meeting: Hoãn Đến 10 Giờ & Hỏi Phòng Họp", "Quản lý đồng ý hoãn đến 10 giờ sáng mai, nhân viên hỏi phòng họp B cho 8 người.", t1[2:4]),
        ("Meeting: Đặt Phòng Họp B & Hỏi Máy Chiếu", "Quản lý kiểm tra lịch, đặt phòng họp B và nhân viên hỏi thêm về máy chiếu.", t1[4:6]),
        ("Meeting: Xác Nhận Thiết Bị & Cập Nhật Agenda", "Phòng có sẵn máy chiếu mới và bảng trắng; nhân viên sẽ cập nhật chương trình họp.", t1[6:8]),
        ("Meeting: Nhắc Thông Báo Cho Người Tham Dự", "Quản lý dặn thông báo đổi phòng cho mọi người tham dự và nhân viên cảm ơn.", t1[8:10]),
    ], tag_suffix="TOEIC OFFICE")

    scen2 = OFFICE_DATA["scenarios"][2]
    t2 = scen2["sampleDialogue"]
    build_standard_scenario(prs, scen2, "02", char_admin, char_employee, [
        ("Supplies: Báo Máy Photocopy Bị Kẹt Giấy", "Nhân viên báo máy photocopy ở tầng mình bị hỏng do kẹt giấy nặng.", t2[0:2]),
        ("Supplies: Gọi Kỹ Thuật Viên Sửa Máy", "Giấy kẹt sâu bên trong nên nhân viên hành chính đề nghị gọi kỹ thuật viên.", t2[2:4]),
        ("Supplies: Dùng Tạm Máy In Tầng 3 & Báo Hết Mực", "Hành chính hướng dẫn in tạm ở tầng 3; nhân viên báo hết hộp mực đen.", t2[4:6]),
        ("Supplies: Kiểm Tra Văn Phòng Phẩm Cần Đặt Thêm", "Hành chính hỏi thêm và nhân viên báo sắp hết giấy A4 cùng giấy nhớ.", t2[6:8]),
        ("Supplies: Đặt Hàng Chiều Nay Để Thứ Năm Giao", "Hành chính sẽ đặt hàng ngay chiều nay để thứ Năm giao đủ đồ.", t2[8:10]),
    ], tag_suffix="TOEIC OFFICE")

    scen3 = OFFICE_DATA["scenarios"][3]
    t3 = scen3["sampleDialogue"]
    build_standard_scenario(prs, scen3, "03", char_caller, char_receptionist, [
        ("Phone: Tiếp Nhận Cuộc Gọi & Nhờ Giữ Máy", "Ông Tanaka gọi xin gặp ông Lee; lễ tân mời giữ máy để kiểm tra.", t3[0:2]),
        ("Phone: Báo Ông Lee Đang Họp & Xin Nối Máy", "Ông Lee đang họp, lễ tân xin lỗi và hỏi có muốn nhắn lại hay nối máy hộp thư thoại.", t3[2:4]),
        ("Phone: Ghi Lại Lời Nhắn Xác Nhận Lịch Hẹn", "Ông Tanaka nhờ nhắn xác nhận lịch hẹn 2 giờ chiều mai và hỏi có cần gọi lại không.", t3[4:6]),
        ("Phone: Ghi Số Điện Thoại & Số Máy Lẻ 204", "Ông Tanaka đọc số 555-0192 máy lẻ 204; lễ tân nhắc lại để xác nhận chính xác.", t3[6:8]),
        ("Phone: Chào Tạm Biệt & Chúc Một Ngày Tốt Lành", "Ông Tanaka cảm ơn và lễ tân chúc ông một ngày làm việc tốt lành.", t3[8:10]),
    ], tag_suffix="TOEIC OFFICE")

    return save_deck(prs, OUTPUT_PATH, FALLBACK_PATH)


if __name__ == "__main__":
    main()
