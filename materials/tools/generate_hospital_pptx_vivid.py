# -*- coding: utf-8 -*-
"""Generate Hospital.pptx presentation using shared Editorial Courseware v2 engine."""

import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_DIR = os.path.abspath(os.path.join(SCRIPT_DIR, "..", ".."))
sys.path.extend([SCRIPT_DIR, os.path.join(PROJECT_DIR, "scripts")])

from data_hospital import HOSPITAL_DATA
from irasutoya_deck_engine import (
    add_cover_slide,
    add_hero_vocab_slide,
    build_standard_scenario,
    create_deck,
    save_deck,
)

OUTPUT_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Hospital.pptx")
FALLBACK_PATH = os.path.join(PROJECT_DIR, "materials", "slides", "Hospital_v2.pptx")

VOCAB_IMG_MAP = {
    "appointment": "hosp_vocab_appointment.png",
    "walk-in": "hosp_char_patient.png",
    "insurance card": "hosp_vocab_insurance.png",
    "intake form": "hosp_vocab_symptom.png",
    "allergy": "hosp_vocab_prescription.png",
    "stomachache": "hosp_vocab_stomachache.png",
    "gastritis": "hosp_vocab_stethoscope.png",
    "persistent cough": "hosp_vocab_cough.png",
    "anemia": "hosp_vocab_blood_test.png",
    "dizziness": "hosp_vocab_anemia.png",
    "dosage": "hosp_vocab_prescription.png",
    "iron supplement": "hosp_vocab_medicine.png",
    "cough syrup": "hosp_vocab_flu.png",
    "empty stomach": "hosp_vocab_stomachache.png",
    "medical receipt": "hosp_vocab_receipt.png",
}


def main():
    print("Creating Editorial Courseware v2 presentation for At the Hospital...")
    prs = create_deck()
    add_cover_slide(prs, "At the Hospital 🏥", "MEDICAL & CLINIC ENGLISH • 2026", "hosp_char_doctor.png")

    all_vocab = []
    for scen in HOSPITAL_DATA["scenarios"]:
        if scen["order"] in (1, 2, 3):
            for v in scen.get("vocabulary", []):
                v_copy = dict(v)
                v_copy["category_vi"] = scen["section"]
                all_vocab.append(v_copy)

    for idx, v in enumerate(all_vocab, start=1):
        add_hero_vocab_slide(prs, idx, len(all_vocab), v, VOCAB_IMG_MAP.get(v["word"], "hosp_vocab_symptom.png"), "Từ vựng trọng tâm Bệnh Viện & Phòng Khám")

    char_patient = {"img": "hosp_char_patient.png", "role": "Patient"}

    scen1 = HOSPITAL_DATA["scenarios"][1]
    t1 = scen1["sampleDialogue"]
    build_standard_scenario(prs, scen1, "01", {"img": "hosp_char_receptionist.png", "role": "Receptionist"}, char_patient, [
        ("Reception: Chào Hỏi & Khám Vãng Lai", "Bệnh nhân chưa đặt hẹn trước đến khám vì đau dạ dày và chóng mặt.", t1[0:2]),
        ("Reception: Xuất Trình Hộ Chiếu & Thẻ Bảo Hiểm", "Lễ tân kiểm tra giấy tờ và đưa phiếu khai thông tin y tế.", t1[2:4]),
        ("Reception: Khai Tiền Sử Bệnh & Dị Ứng Thuốc", "Bệnh nhân ghi rõ tiền sử đau dạ dày và dị ứng penicillin.", t1[4:6]),
        ("Reception: Nhận Số Thứ Tự & Hướng Dẫn Chờ Khám", "Lễ tân cấp số B-14 và chỉ dẫn lên Khu vực Chờ số 2.", t1[6:8]),
    ], tag_suffix="MEDICAL ENGLISH")

    scen2 = HOSPITAL_DATA["scenarios"][2]
    t2 = scen2["sampleDialogue"]
    build_standard_scenario(prs, scen2, "02", {"img": "hosp_char_doctor.png", "role": "Dr. Sarah Chen"}, char_patient, [
        ("Consultation: Mô Tả Đau Dạ Dày, Cúm & Ho Dai Dẳng", "Bác sĩ Sarah Chen hỏi thăm thời điểm khởi phát các triệu chứng.", t2[0:2]),
        ("Consultation: Thăm Khám Sốt, Họng & Thiếu Máu", "Bác sĩ đo nhiệt độ, nghe phổi và hỏi về cơn chóng mặt.", t2[2:4]),
        ("Consultation: Chẩn Đoán Viêm Dạ Dày & Xét Nghiệm Máu", "Bác sĩ nghi ngờ viêm dạ dày, cúm và chỉ định xét nghiệm thiếu máu.", t2[4:6]),
        ("Consultation: Kê Đơn Thuốc Dạ Dày, Cúm, Ho & Sắt", "Bác sĩ giải thích không cần nhịn ăn xét nghiệm và kê 4 loại thuốc.", t2[6:8]),
        ("Consultation: Xác Nhận Không Chứa Penicillin", "Bác sĩ đảm bảo đơn thuốc an toàn dị ứng và chỉ dẫn sang phòng xét nghiệm.", t2[8:10]),
    ], tag_suffix="MEDICAL ENGLISH")

    scen3 = HOSPITAL_DATA["scenarios"][3]
    t3 = scen3["sampleDialogue"]
    build_standard_scenario(prs, scen3, "03", {"img": "hosp_char_pharmacist.png", "role": "Pharmacist"}, char_patient, [
        ("Pharmacy: Chuẩn Bị Đơn Thuốc & Hỏi Liều Dùng", "Dược sĩ đối chiếu đơn thuốc và phiếu xét nghiệm cùng bệnh nhân.", t3[0:2]),
        ("Pharmacy: Uống Thuốc Dạ Dày Lúc Đói & Cúm Sau Ăn", "Dược sĩ dặn uống thuốc dạ dày trước ăn 30 phút và thuốc cúm sau ăn.", t3[2:4]),
        ("Pharmacy: Hướng Dẫn Si-rô Ho & Viên Sắt Thiếu Máu", "Dược sĩ hướng dẫn uống si-rô ho và uống viên sắt cùng nước cam.", t3[4:6]),
        ("Pharmacy: Đồng Chi Trả Bảo Hiểm & Hóa Đơn Y Tế", "Thanh toán phần đồng chi trả $28 bằng thẻ và nhận hóa đơn chi tiết.", t3[6:9]),
    ], tag_suffix="MEDICAL ENGLISH")

    return save_deck(prs, OUTPUT_PATH, FALLBACK_PATH)


if __name__ == "__main__":
    main()
