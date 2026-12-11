# Ý Tưởng Thiết Kế Chủ Đề: Job Interview (CS Docs & Freight Forwarding)

## 1. Problem Statement (Vấn đề cốt lõi)
Học viên là chuyên viên đã có 2-3 năm kinh nghiệm thực tế về Customer Service & Chứng từ xuất nhập khẩu (CS Docs) trong ngành Logistics / Freight Forwarding, nhưng khi bước vào vòng phỏng vấn tiếng Anh với Senior HR / Talent Acquisition Lead, họ thường mắc 3 điểm nghẽn lớn:
1. **Trình bày kiểu sinh viên mới ra trường:** Liệt kê chung chung về tuổi tác, sở thích hoặc kể lể nhiệm vụ hằng ngày ("I do paperwork", "I type emails") thay vì khẳng định năng lực bằng số liệu định lượng (150 TEUs/tuần, 99.2% độ chính xác chứng từ, zero late penalty).
2. **Lúng túng trước câu hỏi hành vi (Behavioral questions):** Không biết cách cấu trúc câu chuyện xử lý sự cố căng thẳng (sai manifest, rớt tàu, nộp phạt D&D) theo mô hình chuẩn quốc tế STAR (Situation - Task - Action - Result).
3. **Trả lời vụng về về lý do chuyển việc & bỏ lỡ phần hỏi ngược lại:** Dễ rơi vào bẫy than phiền công ty cũ, và khi HR hỏi *"Do you have any questions for us?"* thì chỉ đáp *"No, I'm good"*, đánh mất cơ hội thể hiện tư duy đồng hành chiến lược.

## 2. Recommended Direction (Định hướng giải pháp)
Xây dựng một hệ sinh thái học tập đa kênh đồng bộ từ Single Source of Truth (`scripts/data_interview.py`), tập trung vào 4 kịch bản thực chiến:
- **Scenario 0 (Free Talk AI):** Mô phỏng phòng phỏng vấn mở không giới hạn với AI Senior HR Lead (Ms. Clara Vance).
- **Scenario 1 (Professional Pitch):** Mở màn bản pitch 2 phút của chuyên viên 3 năm kinh nghiệm, làm chủ quy trình kiểm tra kép và duy trì tỷ lệ khách hàng thân thiết 96%.
- **Scenario 2 (STAR Crisis Escalation):** Xử lý khủng hoảng sai lệch trọng lượng và mã HS code lô hàng lạnh (reefer) chỉ 2 tiếng trước giờ cắt máng SI của hãng tàu, trực tiếp gọi hotline trưởng nhóm hãng tàu để xin cấp quyền sửa khẩn cấp và miễn phí phạt.
- **Scenario 3 (Positive Transition & Strategic Reverse Inquiries):** Chuyển hóa lý do nhảy việc thành khát vọng vươn tầm các tài khoản doanh nghiệp đa quốc gia và khai thác hệ thống chuyển đổi số TMS, kèm bộ 3 câu hỏi chiến lược đặt ngược lại cho nhà tuyển dụng.

## 3. Not Doing (and Why)
- **Không dạy tiếng Anh phỏng vấn cho người mới bắt đầu (Entry-level / Fresh Grad):** Tập trung 100% vào ngữ cảnh chuyên viên đã có kinh nghiệm thực tế (bỏ qua các câu hỏi lý thuyết kiểu "học trường gì", "sở thích là gì").
- **Không dạy tiếng Anh sách vở hàn lâm:** Tuyệt đối tuân thủ 4 Quy tắc Vàng về độ tự nhiên (No verbatim echoing, natural request grouping, situational logic, colloquial fillers & professional poise).
- **Không dùng slide 4:3 chữ nhỏ:** Slide 16:9 chuẩn Widescreen, toàn bộ cỡ chữ $\ge 14pt$, Hero Cards 1 từ / 1 slide kèm minh họa Irasutoya transparent PNG, avatar gắn trực tiếp vào từng lượt thoại.

## 4. Key Success Metrics (Tiêu chí thành công đã nghiệm thu)
1. **Kiểm thử hệ thống:** `node scripts/verify_topics.js` hợp lệ 100% (9 topics, 49 scenarios, 172 vocabs).
2. **Next.js Production Build:** `npm run build` thành công mã thoát `0`, không có lỗi TypeScript hay JSX.
3. **Kiểm toán hình học Slide (GenOffice Audit):** Toàn bộ 38 slide của `Interview.pptx` đạt 0 lỗi, 0 cảnh báo (`issues: []`).
4. **Học liệu đa kênh:** Đồng bộ trọn vẹn Markdown giáo trình, JSON web app, slide PowerPoint 16:9, outline plain text, flashcard Quizlet và bộ prompt Google NotebookLM.
