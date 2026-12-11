# -*- coding: utf-8 -*-
"""Generate Convenience Store.pptx presentation using shared Editorial Courseware v2 engine."""

import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.extend([SCRIPT_DIR, os.path.join(PROJECT_DIR, "scripts")])

from data_convenience_store import CONVENIENCE_STORE_DATA
from irasutoya_deck_engine import (
    add_cover_slide,
    add_hero_vocab_slide,
    build_standard_scenario,
    create_deck,
    save_deck,
)

OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Convenience Store.pptx")
FALLBACK_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Convenience Store_v2.pptx")

VOCAB_IMG_MAP = {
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


def main():
    print("Creating Editorial Courseware v2 presentation for At the Convenience Store...")
    prs = create_deck()
    add_cover_slide(prs, "At the Convenience Store 🏪", "CONVENIENCE STORE ENGLISH • 2026", "cs_deco_store.png")

    all_vocab = []
    for scen in CONVENIENCE_STORE_DATA["scenarios"]:
        if scen["order"] in (1, 2, 3):
            for v in scen.get("vocabulary", []):
                v_copy = dict(v)
                v_copy["category_vi"] = scen["section"]
                all_vocab.append(v_copy)

    for idx, v in enumerate(all_vocab, start=1):
        add_hero_vocab_slide(prs, idx, len(all_vocab), v, VOCAB_IMG_MAP.get(v["word"], "cs_deco_store.png"), "Từ vựng trọng tâm Cửa Hàng Tiện Lợi")

    char_cashier = {"img": "cs_char_cashier.png", "role": "Cashier"}
    char_customer = {"img": "cs_char_customer.png", "role": "Customer"}

    scen1 = CONVENIENCE_STORE_DATA["scenarios"][1]
    t1 = scen1["sampleDialogue"]
    build_standard_scenario(prs, scen1, "01", char_cashier, char_customer, [
        ("Hot Food: Nhờ Hâm Nóng Hộp Cơm Gà", "Khách nhờ nhân viên hâm nóng hộp cơm gà ở quầy.", t1[0:2]),
        ("Hot Food: Chọn Độ Nóng & Gọi Thêm Combo", "Khách chọn hâm nóng kỹ và gọi combo bánh mì kẹp trà đá.", t1[2:4]),
        ("Hot Food: Quay Lò Vi Sóng & Đợi Tại Quầy", "Nhân viên bỏ cơm vào lò vi sóng, khách đợi ngay tại quầy.", t1[4:6]),
        ("Hot Food: Xin Đũa, Khăn Giấy & Dụng Cụ Ăn", "Khách xin đũa, khăn giấy và thêm dụng cụ ăn uống cho bạn.", t1[6:8]),
        ("Hot Food: Nhận Đồ Ăn Nóng & Cảm Ơn", "Nhân viên đưa đồ ăn nóng cẩn thận và chúc khách ngon miệng.", t1[8:10]),
    ], tag_suffix="CONVENIENCE STORE")

    scen2 = CONVENIENCE_STORE_DATA["scenarios"][2]
    t2 = scen2["sampleDialogue"]
    build_standard_scenario(prs, scen2, "02", char_cashier, char_customer, [
        ("Pickup & Top-Up: Hỏi Nhận Gói Hàng Tại Quầy", "Khách đến cửa hàng tiện lợi để nhận gói hàng đặt online.", t2[0:2]),
        ("Pickup & Top-Up: Xuất Trình Mã Nhận Hàng & ID", "Nhân viên kiểm tra mã nhận hàng trên điện thoại và giấy tờ tùy thân.", t2[2:4]),
        ("Pickup & Top-Up: Ký Nhận Hàng & Hỏi Dịch Vụ Thêm", "Khách ký nhận gói hàng rồi hỏi nạp tiền điện thoại và đóng tiền điện.", t2[4:6]),
        ("Pickup & Top-Up: Chọn Mệnh Giá Nạp & Đưa Mã Vạch", "Khách nạp 20 đô vào điện thoại và đưa mã vạch hóa đơn tiền điện.", t2[6:8]),
        ("Pickup & Top-Up: Quét Mã Vạch & Hoàn Tất Giao Dịch", "Nhân viên quét mã vạch và xử lý xong cả hai dịch vụ nhanh chóng.", t2[8:10]),
    ], tag_suffix="CONVENIENCE STORE")

    scen3 = CONVENIENCE_STORE_DATA["scenarios"][3]
    t3 = scen3["sampleDialogue"]
    build_standard_scenario(prs, scen3, "03", char_cashier, char_customer, [
        ("Checkout: Mang Đồ Ra Quầy Thanh Toán", "Khách thanh toán mấy gói bim bim và một chai nước.", t3[0:2]),
        ("Checkout: Quét App Cửa Hàng Tích Điểm", "Nhân viên hỏi app tích điểm và quét mã cho khách.", t3[2:4]),
        ("Checkout: Từ Chối Túi Nilon Vì Mang Túi Riêng", "Khách lịch sự từ chối túi đựng vì đã mang sẵn túi riêng.", t3[4:6]),
        ("Checkout: Thanh Toán Không Chạm & Sự Cố Hết Pin", "Khách định chạm ví điện tử nhưng điện thoại hết pin nên trả tiền mặt.", t3[6:8]),
        ("Checkout: Nhận Tiền Thừa & Hóa Đơn", "Nhân viên trả lại 11 đô 50 xu tiền thừa cùng hóa đơn.", t3[8:10]),
    ], tag_suffix="CONVENIENCE STORE")

    return save_deck(prs, OUTPUT_PATH, FALLBACK_PATH)


if __name__ == "__main__":
    main()
