# -*- coding: utf-8 -*-
"""Generate Shopping.pptx presentation using shared Editorial Courseware v2 engine."""

import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.extend([SCRIPT_DIR, os.path.join(PROJECT_DIR, "scripts")])

from data_shopping import SHOPPING_DATA
from irasutoya_deck_engine import (
    add_cover_slide,
    add_hero_vocab_slide,
    build_standard_scenario,
    create_deck,
    save_deck,
)

OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Shopping.pptx")
FALLBACK_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Shopping_v2.pptx")

VOCAB_ASSET_MAP = {
    "demo unit": "shop_vocab_demo_unit",
    "battery life": "shop_vocab_battery",
    "compatible": "shop_vocab_compatible",
    "in stock": "shop_vocab_in_stock",
    "trade-in": "shop_vocab_trade_in",
    "warranty": "shop_vocab_warranty",
    "return policy": "shop_vocab_return_policy",
    "tax refund": "shop_vocab_tax_refund",
    "sensitive skin": "shop_vocab_sensitive_skin",
    "fragrance-free": "shop_vocab_fragrance_free",
    "non-comedogenic": "shop_vocab_non_comedogenic",
    "tester": "shop_vocab_tester",
    "patch test": "shop_vocab_patch_test",
    "travel-size": "shop_vocab_travel_size",
    "shade": "shop_vocab_shade",
    "expiration date": "shop_vocab_expiry",
    "aisle": "shop_vocab_aisle",
    "organic": "shop_vocab_organic",
    "free-range": "shop_vocab_free_range",
    "fresh produce": "shop_vocab_produce",
    "sell-by date": "shop_vocab_sell_by",
    "self-checkout": "shop_vocab_self_checkout",
    "reusable bag": "shop_vocab_reusable_bag",
    "loyalty card": "shop_vocab_loyalty_card",
}


def main():
    print("Creating Editorial Courseware v2 presentation for Smart Shopping...")
    prs = create_deck()
    add_cover_slide(prs, "Smart Shopping 🛍️", "TECH • COSMETICS • GROCERIES • 2026", "shop_cover.png")

    category_labels = {
        1: "Kịch bản 1 • Cửa hàng Công nghệ (Tech & Electronics)",
        2: "Kịch bản 2 • Cửa hàng Mỹ phẩm (Cosmetics & Duty-Free)",
        3: "Kịch bản 3 • Siêu thị Thực phẩm (Supermarket & Groceries)",
    }
    all_vocabs = []
    for s_idx in (1, 2, 3):
        for v in SHOPPING_DATA["scenarios"][s_idx]["vocabulary"]:
            v_copy = dict(v)
            v_copy["category_vi"] = category_labels[s_idx]
            all_vocabs.append(v_copy)

    for idx, v in enumerate(all_vocabs, start=1):
        add_hero_vocab_slide(prs, idx, len(all_vocabs), v, VOCAB_ASSET_MAP.get(v["word"], "shop_cover"), "Từ vựng trọng tâm Mua Sắm")

    char_customer = {"img": "shop_char_customer.png", "role": "Customer"}

    scen1 = SHOPPING_DATA["scenarios"][1]
    t1 = scen1["sampleDialogue"]
    build_standard_scenario(prs, scen1, "01", {"img": "shop_char_tech.png", "role": "Tech Specialist"}, char_customer, [
        ("Tech Store: Thử Máy Trưng Bày & Hỏi Thông Số", "Khách hỏi mua tai nghe chống ồn, xin thử máy trưng bày và xem thông số pin.", t1[0:2]),
        ("Tech Store: Độ Tương Thích, Kho Hàng & Thu Cũ Đổi Mới", "Nhân viên xác nhận tương thích iOS/Android; khách hỏi tồn kho và trade-in.", t1[2:4]),
        ("Tech Store: Bảo Hành Quốc Tế & Chính Sách Đổi Trả", "Khách chốt mua hộp mới nguyên seal và hỏi kỹ về bảo hành, đổi trả.", t1[4:6]),
        ("Tech Store: Thủ Tục Hoàn Thuế & Apple Pay", "Nhân viên xác nhận bảo hành 1 năm, 14 ngày đổi trả; khách xin form hoàn thuế.", t1[6:8]),
    ], tag_suffix="SMART SHOPPING")

    scen2 = SHOPPING_DATA["scenarios"][2]
    t2 = scen2["sampleDialogue"]
    build_standard_scenario(prs, scen2, "02", {"img": "shop_char_beauty.png", "role": "Beauty Advisor"}, char_customer, [
        ("Cosmetics: Tư Vấn Da Nhạy Cảm & Không Hương Liệu", "Khách tìm kem dưỡng cho da hỗn hợp nhạy cảm, không bít tắc lỗ chân lông.", t2[0:2]),
        ("Cosmetics: Dùng Thử Tester, Patch Test & Cỡ Du Lịch", "Khách thử chất kem lên cổ tay và hỏi bản travel-size mang lên máy bay.", t2[2:4]),
        ("Cosmetics: Chọn Đúng Tông Màu (Shade Matching)", "Nhân viên giới thiệu tuýp 50ml và hỗ trợ khách tìm tông kem nền hợp da.", t2[4:6]),
        ("Cosmetics: Hạn Sử Dụng & Mẫu Thử Tặng Kèm", "Nhân viên kiểm tra hạn dùng dưới đáy hộp; khách chốt đơn và xin sample.", t2[6:8]),
    ], tag_suffix="SMART SHOPPING")

    scen3 = SHOPPING_DATA["scenarios"][3]
    t3 = scen3["sampleDialogue"]
    build_standard_scenario(prs, scen3, "03", {"img": "shop_char_supermarket.png", "role": "Store Staff"}, char_customer, [
        ("Supermarket: Hỏi Dãy Hàng Sữa Hữu Cơ & Trứng", "Khách hỏi nhân viên lối đi đến khu sữa hữu cơ và trứng gà thả vườn.", t3[0:2]),
        ("Supermarket: Nông Sản Tươi, Hạn Dùng & Cân Hoa Quả", "Nhân viên nhắc xem hạn dùng ở hàng sau; khách hỏi cách cân táo và bơ.", t3[2:4]),
        ("Supermarket: Quầy Tự Thanh Toán & Túi Vải Mang Theo", "Khách ra quầy self-checkout và gặp máy báo bíp khi đặt túi cá nhân lên cân.", t3[4:6]),
        ("Supermarket: Bấm Xác Nhận Túi Cá Nhân & Thẻ Thành Viên", "Nhân viên hỗ trợ bấm 'Own Bag'; khách quét thẻ tích điểm và lấy hóa đơn.", t3[6:8]),
    ], tag_suffix="SMART SHOPPING")

    return save_deck(prs, OUTPUT_PATH, FALLBACK_PATH)


if __name__ == "__main__":
    main()
