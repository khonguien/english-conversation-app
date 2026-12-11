# -*- coding: utf-8 -*-
"""Generate Transportation.pptx presentation using shared Editorial Courseware v2 engine."""

import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.extend([SCRIPT_DIR, os.path.join(PROJECT_DIR, "scripts")])

from data_transportation import TRANSPORTATION_DATA
from irasutoya_deck_engine import (
    add_cover_slide,
    add_hero_vocab_slide,
    build_standard_scenario,
    create_deck,
    save_deck,
)

OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Transportation.pptx")
FALLBACK_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Transportation_v2.pptx")

VOCAB_IMG_MAP = {
    "fare": "vocab_fare.png",
    "transfer": "vocab_transfer.png",
    "landmark": "vocab_landmark.png",
    "taximeter": "vocab_taximeter.png",
    "drop off": "vocab_drop_off.png",
    "keep the change": "vocab_keep_the_change.png",
    "turnstile": "vocab_turnstile.png",
    "platform": "vocab_platform.png",
    "rechargeable card": "vocab_rechargeable_card.png",
    "intersection": "vocab_intersection.png",
    "within walking distance": "vocab_within_walking_distance.png",
    "blocks": "vocab_blocks.png",
}


def main():
    print("Creating Editorial Courseware v2 presentation for Transportation...")
    prs = create_deck()
    add_cover_slide(prs, "Getting Around & Transportation 🚕", "URBAN TRANSIT & NAVIGATION • CURRICULUM 2026", "char_taxi_driver.png")

    all_vocab = []
    for scen in TRANSPORTATION_DATA["scenarios"]:
        for v in scen.get("vocabulary", []):
            v_copy = dict(v)
            v_copy["category_vi"] = scen["section"]
            all_vocab.append(v_copy)

    for idx, v in enumerate(all_vocab, start=1):
        img_file = VOCAB_IMG_MAP.get(v["word"], f"vocab_{v['word'].replace(' ', '_')}.png")
        add_hero_vocab_slide(prs, idx, len(all_vocab), v, img_file, "Từ vựng trọng tâm Giao Thông & Di Chuyển")

    scen1 = TRANSPORTATION_DATA["scenarios"][1]
    t1 = scen1["sampleDialogue"]
    build_standard_scenario(prs, scen1, "01", {"img": "char_taxi_driver.png", "role": "Taxi Driver"}, {"img": "char_passenger.png", "role": "Passenger"}, [
        ("Taking a Taxi: Báo Điểm Đến & Yêu Cầu Bật Đồng Hồ Cước", "Hành khách vẫy taxi, báo điểm đến Marina Bay Sands và yêu cầu tài xế bật taximeter.", t1[:3]),
        ("Taking a Taxi: Chọn Đường Cao Tốc, Điểm Trả Khách & Tip Tiền Thối", "Tài xế đi tuyến cao tốc theo yêu cầu, tới sảnh chính và khách gửi tip tiền thừa.", t1[3:]),
    ], tag_suffix="TRANSPORTATION")

    scen2 = TRANSPORTATION_DATA["scenarios"][2]
    t2 = scen2["sampleDialogue"]
    build_standard_scenario(prs, scen2, "02", {"img": "char_station_staff.png", "role": "Station Staff"}, {"img": "char_traveler.png", "role": "Traveler"}, [
        ("Metro Ticket Kiosk: Hỏi Máy Bán Vé & Mua Thẻ IC Nạp Tiền", "Khách dùng máy bán vé tự động tại ga, nhân viên hỗ trợ mua thẻ nạp tiền tiện lợi.", t2[:3]),
        ("Metro Navigation: Tìm Sân Ga Platform 2 & Cổng Thoát Ra", "Nhân viên hướng dẫn khách sang Sân ga số 2 Tuyến Xanh lá và đi ra Cổng B.", t2[3:]),
    ], tag_suffix="TRANSPORTATION")

    scen3 = TRANSPORTATION_DATA["scenarios"][3]
    t3 = scen3["sampleDialogue"]
    build_standard_scenario(prs, scen3, "03", {"img": "char_local_resident.png", "role": "Local Resident"}, {"img": "char_lost_tourist.png", "role": "Lost Tourist"}, [
        ("Asking for Directions: Tiếp Cận Người Dân & Hỏi Đường Ga Tàu", "Khách bị lạc đường trên phố, tiếp cận người dân hỏi cách đi tới Ga Tàu Trung Tâm khi điện thoại hết pin.", t3[:3]),
        ("Asking for Directions: Nhận Diện Mốc Ngã Tư & Rẽ Sang Phố Elm", "Người dân chỉ đường đi thẳng qua 2 dãy nhà, rẽ trái tại hiệu thuốc vào phố Elm.", t3[3:6]),
        ("Asking for Directions: Nhận Diện Tháp Đồng Hồ & Xác Nhận Cự Ly", "Người dân chỉ tháp đồng hồ bên tay phải, xác nhận chỉ mất 7-8 phút đi bộ.", t3[6:]),
    ], tag_suffix="TRANSPORTATION")

    return save_deck(prs, OUTPUT_PATH, FALLBACK_PATH)


if __name__ == "__main__":
    main()
