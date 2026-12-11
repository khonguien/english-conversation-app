# 🏥 Prompts NotebookLM Tạo Slide PowerPoint & Podcast (Topic: At the Hospital)

Tài liệu này cung cấp các prompt được tối ưu hóa đặc biệt để **dán vừa 100% vào ô Customize (Focus Prompt)** của tính năng **Slide Deck** và **Audio Overview** trên NotebookLM mà không bị tràn bộ nhớ hay cắt bớt ký tự.

---

## 🚀 Hướng Dẫn Nhanh Trên NotebookLM

1. Truy cập [NotebookLM](https://notebooklm.google.com/) và tải file [`hospital.md`](file:///D:/Desktop/English%20in%20Conservation/materials/documents/Hospital/hospital.md) vào mục **Sources (Nguồn tài liệu)**.
2. Tại bảng **Studio** (cột bên phải):
   - **Để tạo Slide PowerPoint:** Chọn **Slide Deck** -> bấm biểu tượng bánh răng / nút **Customize (Tùy chỉnh)**.
   - Chọn một trong các phiên bản prompt bên dưới, dán vào ô **Focus Prompt** và bấm **Generate**.
   - **Để tạo Podcast / Audio Overview:** Chọn **Audio Overview** -> bấm **Customize** -> dán prompt ở Phiên bản 3 -> bấm **Generate**.

---

## 🌟 PHIÊN BẢN 1: FOCUS PROMPT CHUẨN (~670 ký tự - KHUYÊN DÙNG CHO SLIDE)
> *Bao quát trọn vẹn 3 kịch bản (Tiếp tân, Khám bác sĩ, Quầy thuốc), 15 từ vựng cốt lõi và mẫu câu phản xạ.*

```text
Create a 16-slide ESL presentation deck from the Hospital source.
STYLE GUIDELINES:
- Clean medical teal & warm amber palette on crisp white background. Title: 24pt bold, Body: 14pt+.
- Split Layout: Left = Bilingual EN/VI lesson content with IPA; Right = Clear clinic/hospital scene concept.
SLIDE DECK OUTLINE:
1. Cover: English in Conversation - At the Hospital
2. Agenda: 15 Core Vocab, 3 Real Dialogues, Hospital Survival Phrasebook
3-6. Core Vocab (Reception, Symptoms: stomachache/flu/cough/anemia, Pharmacy & Billing)
7-12. 3 Bilingual Roleplay Dialogues (Reception & Intake Form, Dr. Sarah Chen Consultation, Pharmacy Dosage & Insurance Receipt)
13-15. 15 Essential Hospital Phrases Drill (Reception, Symptoms, Pharmacy)
16. Summary & Clinic Survival Cheat Sheet
```

---

## ⚡ PHIÊN BẢN 2: BẢN SIÊU RÚT GỌN (~290 ký tự)
> *Dành cho trường hợp ô nhập liệu bị giới hạn độ dài ký tự ngặt nghèo.*

```text
Generate a 12-slide ESL deck from the Hospital source.
STYLE: Medical teal & amber, 14pt+ readable body text, bilingual EN/VI with IPA.
STRUCTURE:
- Slide 1-2: Cover & Agenda
- Slides 3-5: Key Vocab (intake form, stomachache, gastritis, persistent cough, anemia, dosage, receipt)
- Slides 6-11: 3 Dialogues (Reception, Doctor, Pharmacy)
- Slide 12: 15 Essential Phrases Cheat Sheet
```

---

## 🎙️ PHIÊN BẢN 3: PROMPT TẠO AUDIO OVERVIEW / PODCAST (DEEP DIVE CONVERSATION)
> *Dán vào ô Customize của tính năng Audio Overview (Podcast 2 người dẫn chuyện) để tạo file audio phân tích bài học.*

```text
Generate an engaging, practical ESL coaching podcast between two friendly hosts discussing the At the Hospital source.
Focus on:
1. Hospital Reception & Check-in: the difference between an appointment and a walk-in visit, showing passport and insurance card, and noting past stomachache history or penicillin allergies on the intake form.
2. Describing Symptoms to Dr. Sarah Chen: how to naturally explain a burning stomachache (gastritis), flu with a persistent dry cough, and dizziness linked to mild anemia, plus asking if fasting is needed for a blood test.
3. Pharmacy & Insurance Billing: understanding dosage timing (stomach medicine on an empty stomach vs. flu pills after meals, iron supplements with vitamin C instead of tea/coffee) and requesting an itemized medical receipt for an insurance claim.
Emphasize natural conversational fillers like "Sure thing", "Good catch", "Just to double-check", and clear pronunciation tips.
```

---

## 💡 Mẹo Sử Dụng Thực Chiến
- Đối chiếu trực tiếp với file [`Hospital.pptx`](file:///D:/Desktop/English%20in%20Conservation/materials/slides/Hospital.pptx) đã được sinh tự động bằng Python trong thư mục `materials/slides/`.
- File Podcast Audio Overview (.mp3 / .wav) từ NotebookLM có thể gửi trước cho học viên nghe trước buổi học để làm quen với thuật ngữ y tế thông dụng.
