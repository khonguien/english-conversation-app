# -*- coding: utf-8 -*-
"""Job Interview topic definition (tailored for experienced CS Docs specialists in Logistics & Forwarding)."""

INTERVIEW_DATA = {
    "id": "interview",
    "titleEn": "Job Interview (CS Docs & Forwarding)",
    "titleVi": "Phỏng Vấn Tuyển Dụng (CS Docs Logistics)",
    "icon": "🎯",
    "description": "Luyện phỏng vấn tiếng Anh chuyên sâu cho vị trí CS Docs (Customer Service & Documentation) trong ngành Logistics / Forwarding: tự tin pitch 2-3 năm kinh nghiệm thực chiến, giải quyết sự cố chứng từ - hãng tàu - khách hàng gay gắt theo mô hình STAR, giải trình lý do chuyển việc tinh tế và đặt câu hỏi chiến lược cho Senior HR.",
    "scenarios": [
        {
            "id": "interview-freetalk",
            "order": 0,
            "section": "🌟 THỰC CHIẾN TỰ DO (OPEN ROLEPLAY)",
            "titleEn": "Job Interview Free Talk (Mock Interview Thực Chiến)",
            "titleVi": "Mô phỏng phỏng vấn xin việc không giới hạn",
            "situation": "Phòng phỏng vấn thực chiến tự do: AI đóng vai Trưởng bộ phận Tuyển dụng (Senior Talent Acquisition Lead / HR Lead) của một tập đoàn Global Freight Forwarding hàng đầu. Bạn đóng vai Chuyên viên CS Docs đã có 2-3 năm kinh nghiệm thực tế. Bạn có thể tự do luyện tập bất kỳ câu hỏi nào: giới thiệu năng lực cốt lõi, giải trình sự cố B/L, xử lý claim khách hàng, đến thương lượng đãi ngộ và lộ trình thăng tiến!",
            "isFreeTalk": True,
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Ms. Clara Vance",
                    "titleEn": "Senior Talent Acquisition Lead",
                    "titleVi": "Trưởng bộ phận Tuyển dụng (HR Lead)",
                    "avatar": "👩‍💼"
                },
                "user": {
                    "id": "user",
                    "name": "Alex",
                    "titleEn": "Experienced CS Docs Specialist",
                    "titleVi": "Chuyên viên CS Docs (Ứng viên)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Good afternoon, Alex! Thank you for taking the time to join this first-round interview for our CS Documentation Specialist position. I've reviewed your resume and noticed your solid operational track record. To kick things off, could you walk me through your professional journey and what prompted you to explore new opportunities with us today?",
            "initialMessageVi": "Chào buổi chiều Alex! Cảm ơn bạn đã dành thời gian tham gia vòng phỏng vấn đầu tiên cho vị trí Chuyên viên CS & Chứng từ hôm nay. Tôi đã xem qua hồ sơ và rất ấn tượng với quá trình làm việc thực chiến của bạn. Để bắt đầu, bạn có thể tóm tắt hành trình nghề nghiệp của mình và điều gì đã thôi thúc bạn tìm kiếm cơ hội mới tại công ty chúng tôi hôm nay không?",
            "vocabulary": [
                {
                    "id": "vocab-i0-1",
                    "word": "track record",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈtræk rekərd/",
                    "meaningVi": "thành tích, bề dày kinh nghiệm thực tế đã được chứng minh qua số liệu cụ thể",
                    "synonyms": ["proven history (lịch sử chứng minh)", "past performance (hiệu suất quá khứ)"],
                    "antonyms": ["unproven background (chưa có kinh nghiệm thực tế)"],
                    "collocations": [
                        "proven track record: thành tích đã được chứng minh",
                        "solid track record in logistics: bề dày kinh nghiệm vững chắc trong ngành logistics",
                        "demonstrate a track record: thể hiện rõ năng lực và thành tích"
                    ],
                    "exampleEn": "I have a proven track record of managing over 150 TEUs weekly with zero documentation penalties.",
                    "exampleVi": "Tôi có thành tích thực tế quản lý hơn 150 TEU mỗi tuần mà không phát sinh bất kỳ khoản phạt chứng từ nào."
                },
                {
                    "id": "vocab-i0-2",
                    "word": "competency",
                    "partOfSpeech": "n",
                    "ipa": "/ˈkɑːmpɪtənsi/",
                    "meaningVi": "năng lực cốt lõi, kỹ năng chuyên môn cần thiết để hoàn thành công việc xuất sắc",
                    "synonyms": ["core capability (năng lực cốt lõi)", "proficiency (sự thành thạo)", "expertise (chuyên môn)"],
                    "antonyms": ["incompetence (sự kém cỏi)", "deficiency (sự thiếu hụt)"],
                    "collocations": [
                        "core competency: năng lực cốt lõi",
                        "operational competency: năng lực vận hành thực tế",
                        "demonstrate strong competencies: thể hiện các kỹ năng chuyên môn vững vàng"
                    ],
                    "exampleEn": "My core competency lies in handling ocean freight documentation and managing strict cut-off schedules.",
                    "exampleVi": "Năng lực cốt lõi của tôi nằm ở việc xử lý chứng từ vận tải đường biển và quản lý các mốc giờ cắt máng ngặt nghèo."
                },
                {
                    "id": "vocab-i0-3",
                    "word": "freight forwarding",
                    "partOfSpeech": "n phr",
                    "ipa": "/freɪt ˈfɔːrwərdɪŋ/",
                    "meaningVi": "dịch vụ giao nhận vận tải hàng hóa quốc tế",
                    "synonyms": ["cargo logistics (hậu cần vận tải)", "international transport (vận tải quốc tế)"],
                    "antonyms": [],
                    "collocations": [
                        "international freight forwarding: giao nhận vận tải quốc tế",
                        "freight forwarding firm: công ty giao nhận vận tải",
                        "global forwarding operations: hoạt động giao nhận toàn cầu"
                    ],
                    "exampleEn": "I have spent the last three years working in international freight forwarding, focusing on key transpacific accounts.",
                    "exampleVi": "Tôi đã gắn bó suốt 3 năm qua trong ngành giao nhận vận tải quốc tế, chuyên phụ trách các tài khoản khách hàng lớn tuyến xuyên Thái Bình Dương."
                }
            ],
            "suggestedHints": [
                "I have over three years of hands-on experience handling ocean and air documentation.",
                "My primary strength is resolving shipping discrepancies before vessel cut-off.",
                "I'm looking for a more dynamic environment where I can handle multinational accounts.",
                "Could you share what you value most in a CS Docs Specialist during their first six months?"
            ]
        },
        {
            "id": "interview-self-pitch",
            "order": 1,
            "section": "PHẦN 1: KHỞI ĐẦU PHỎNG VẤN & PITCH KINH NGHIỆM",
            "titleEn": "Professional Pitch & Core Competencies",
            "titleVi": "Giới thiệu bản thân chuyên nghiệp & Khẳng định năng lực CS Docs",
            "situation": "Vòng mở màn: Senior HR Lead mời ứng viên giới thiệu bản thân ('Walk me through your background'). Thay vì nói về sở thích hay tuổi tác, ứng viên đưa ra bản pitch súc tích 2 phút: 3 năm phụ trách CS Docs tuyến Bắc Mỹ và Châu Âu, xử lý hơn 150 TEUs/tuần, phát hành Bill of Lading (B/L) chuẩn xác, phối hợp nhịp nhàng với các hãng tàu lớn (Maersk, ONE, Cosco) và giữ vững chỉ số hài lòng khách hàng trên 96%.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Ms. Clara Vance",
                    "titleEn": "Senior Talent Acquisition Lead",
                    "titleVi": "Trưởng bộ phận Tuyển dụng (HR Lead)",
                    "avatar": "👩‍💼"
                },
                "user": {
                    "id": "user",
                    "name": "Alex",
                    "titleEn": "Experienced CS Docs Specialist",
                    "titleVi": "Chuyên viên CS Docs (Ứng viên)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Welcome, Alex! Let's start with your professional story. Could you walk me through your key responsibilities and achievements over the past couple of years in CS Documentation?",
            "initialMessageVi": "Chào mừng Alex! Chúng ta hãy bắt đầu với câu chuyện nghề nghiệp của bạn nhé. Bạn có thể chia sẻ cụ thể về các trách nhiệm chính cũng như những thành tích nổi bật của bạn trong 2-3 năm làm CS Chứng từ vừa qua không?",
            "vocabulary": [
                {
                    "id": "vocab-i1-1",
                    "word": "Bill of Lading (B/L)",
                    "partOfSpeech": "n phr",
                    "ipa": "/bɪl əv ˈleɪdɪŋ/",
                    "meaningVi": "vận đơn đường biển (chứng từ xác nhận việc bốc dỡ hàng và là bằng chứng của hợp đồng vận chuyển)",
                    "synonyms": ["ocean bill of lading (vận đơn đường biển)", "shipping document (chứng từ vận chuyển)"],
                    "antonyms": [],
                    "collocations": [
                        "issue a Bill of Lading: phát hành vận đơn",
                        "Master B/L vs. House B/L: vận đơn chủ (hãng tàu) vs. vận đơn thứ (forwarder)",
                        "release the original B/L: giao trả vận đơn gốc",
                        "telex release B/L: giải phóng hàng bằng điện giao hàng"
                    ],
                    "exampleEn": "I ensure that every House Bill of Lading matches the shipping instructions precisely to prevent clearance issues.",
                    "exampleVi": "Tôi luôn đảm bảo từng vận đơn House B/L khớp chính xác tuyệt đối với hướng dẫn giao hàng để tránh rắc rối khi thông quan."
                },
                {
                    "id": "vocab-i1-2",
                    "word": "booking confirmation",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈbʊkɪŋ ˌkɑːnfərˈmeɪʃn/",
                    "meaningVi": "xác nhận đặt chỗ tàu / chuyến bay từ hãng vận chuyển",
                    "synonyms": ["booking note (lệnh đặt chỗ)", "carrier confirmation (xác nhận của hãng tàu)"],
                    "antonyms": ["booking cancellation (hủy chỗ)"],
                    "collocations": [
                        "secure a booking confirmation: lấy được xác nhận đặt chỗ từ hãng tàu",
                        "review booking details: kiểm tra chi tiết đặt chỗ (số container, cảng dỡ, giờ cut-off)",
                        "booking confirmation release: phát hành phiếu xác nhận đặt chỗ cho chủ hàng"
                    ],
                    "exampleEn": "Once the shipping line releases the booking confirmation, I immediately dispatch equipment pickup orders to the truckers.",
                    "exampleVi": "Ngay khi hãng tàu nhả xác nhận đặt chỗ, tôi lập tức gửi lệnh lấy vỏ container cho đội xe tải kéo hàng."
                },
                {
                    "id": "vocab-i1-3",
                    "word": "customer retention",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈkʌstəmər rɪˈtenʃn/",
                    "meaningVi": "giữ chân khách hàng, duy trì mối quan hệ và tỷ lệ khách hàng thân thiết",
                    "synonyms": ["client loyalty (lòng trung thành của khách)", "customer repeat business (khách hàng quay lại)"],
                    "antonyms": ["customer churn (tỷ lệ mất khách)"],
                    "collocations": [
                        "high customer retention rate: tỷ lệ giữ chân khách hàng cao",
                        "boost customer retention: nâng cao khả năng giữ chân khách hàng",
                        "customer retention strategy: chiến lược giữ chân khách hàng bằng chất lượng dịch vụ"
                    ],
                    "exampleEn": "Thanks to proactive status updates, our team maintained a 96% customer retention rate across key accounts.",
                    "exampleVi": "Nhờ việc chủ động cập nhật tiến độ lô hàng liên tục, đội ngũ chúng tôi duy trì tỷ lệ giữ chân khách hàng đạt 96% ở các tài khoản chiến lược."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "Welcome, Alex! Let's start with your professional story. Could you walk me through your key responsibilities and achievements over the past couple of years in CS Documentation?",
                    "textVi": "Chào mừng Alex! Chúng ta hãy bắt đầu với câu chuyện nghề nghiệp của bạn nhé. Bạn có thể chia sẻ cụ thể về các trách nhiệm chính cũng như những thành tích nổi bật của bạn trong 2-3 năm làm CS Chứng từ vừa qua không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "Certainly! Over the past three years, I've managed end-to-end customer service and documentation for ocean freight on the Transpacific and European trade lanes. On average, I coordinate around 150 TEUs weekly, which involves drafting Bills of Lading, submitting Shipping Instructions, and filing customs manifests.",
                    "textVi": "Dạ chắc chắn rồi! Trong suốt 3 năm qua, tôi trực tiếp quản lý toàn diện mảng chăm sóc khách hàng và chứng từ hàng hải cho các tuyến vận tải xuyên Thái Bình Dương và Châu Âu. Trung bình mỗi tuần, tôi điều phối khoảng 150 TEU, bao gồm lên dự thảo vận đơn B/L, nộp thông tin SI và truyền manifest hải quan."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "Handling 150 TEUs weekly is quite substantial! How do you maintain documentation accuracy while juggling multiple carrier cut-off times?",
                    "textVi": "Xử lý 150 TEU một tuần là khối lượng công việc khá lớn đấy! Bạn làm thế nào để duy trì độ chính xác tuyệt đối của chứng từ trong khi phải xoay xở với hàng loạt khung giờ cắt máng khác nhau của các hãng tàu?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "I implemented a standardized dual-verification checklist before locking any data into our TMS. Because of that rigorous process, my team achieved a 99.2% documentation accuracy rate with virtually zero late amendment penalties.",
                    "textVi": "Tôi đã thiết lập một bảng kiểm tra đối chiếu kép chuẩn hóa trước khi khóa dữ liệu vào hệ thống quản lý TMS. Nhờ quy trình chặt chẽ đó, nhóm của tôi đạt tỷ lệ chính xác chứng từ tới 99,2% và hầu như không phát sinh bất kỳ khoản phạt sửa vận đơn trễ nào."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "That level of precision is impressive. How actively do you coordinate with carriers and overseas partner agents?",
                    "textVi": "Mức độ tỉ mỉ và chính xác như vậy rất ấn tượng. Bạn phối hợp và làm việc với các hãng tàu cũng như đại lý đối tác nước ngoài sát sao đến mức nào?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "Constantly, on a daily basis. I maintain direct touchpoints with lines like Maersk, ONE, and Cosco to secure booking confirmations and monitor vessel schedules, while providing shippers with proactive milestone alerts before they even have to ask.",
                    "textVi": "Dạ liên tục mỗi ngày ạ. Tôi giữ liên lạc trực tiếp với các hãng tàu lớn như Maersk, ONE và Cosco để chốt chỗ booking và giám sát lịch tàu, đồng thời chủ động cập nhật các mốc hành trình cho chủ hàng trước khi họ cần phải hỏi thăm."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "Proactive updates make all the difference for client trust. It clearly shows you understand the operational heartbeat of freight forwarding.",
                    "textVi": "Chủ động cập nhật tiến độ chính là chìa khóa tạo nên niềm tin với khách hàng. Điều đó chứng tỏ bạn nắm rất chắc nhịp đập vận hành thực tế của ngành logistics."
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "Thank you! I believe seamless documentation is what keeps shipments moving and customers coming back, so I take great pride in getting it right the first time.",
                    "textVi": "Tôi cảm ơn chị! Tôi tin rằng chứng từ chuẩn xác, trơn tru chính là huyết mạch giúp hàng hóa thông suốt và giữ chân khách hàng lâu dài, nên tôi luôn đặt tiêu chí làm chuẩn ngay từ lần đầu tiên."
                }
            ],
            "suggestedHints": [
                "Over the past three years, I've managed end-to-end CS and documentation for ocean freight.",
                "I implemented a standardized checklist that achieved a 99.2% accuracy rate.",
                "I maintain direct touchpoints with major carriers to secure bookings and mitigate roll-over risks."
            ]
        },
        {
            "id": "interview-crisis-star",
            "order": 2,
            "section": "PHẦN 2: XỬ LÝ SỰ CỐ ÁP LỰC (STAR METHOD)",
            "titleEn": "Crisis Handling & Problem Solving under Pressure",
            "titleVi": "Xử lý sự cố chứng từ, hãng tàu & khách hàng gay gắt (Mô hình STAR)",
            "situation": "HR Lead đưa ra câu hỏi hành vi hóc búa: 'Hãy kể về một sự cố vận hành căng thẳng nhất mà bạn từng giải quyết dưới áp lực thời gian'. Ứng viên áp dụng cấu trúc STAR (Situation - Task - Action - Result): Một lô hàng nông sản xuất khẩu bị sai lệch trọng lượng và mã HS code trên B/L nháp chỉ 2 tiếng trước giờ cắt máng (cut-off time). Nếu không sửa kịp, hàng sẽ bị rớt tàu, phát sinh phí Demurrage/Detention hàng nghìn USD. Ứng viên lập tức gọi hotline quản lý hãng tàu xin cấp quyền sửa khẩn cấp, đồng thời trấn an khách hàng và kịp giờ thông quan.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Ms. Clara Vance",
                    "titleEn": "Senior Talent Acquisition Lead",
                    "titleVi": "Trưởng bộ phận Tuyển dụng (HR Lead)",
                    "avatar": "👩‍💼"
                },
                "user": {
                    "id": "user",
                    "name": "Alex",
                    "titleEn": "Experienced CS Docs Specialist",
                    "titleVi": "Chuyên viên CS Docs (Ứng viên)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "In logistics, high-stakes crises and tight deadlines are everyday reality. Could you share a specific incident where a serious documentation discrepancy threatened a shipment, and how you resolved it under intense pressure?",
            "initialMessageVi": "Trong ngành logistics, các sự cố căng thẳng và hạn chót ngặt nghèo là chuyện diễn ra hàng ngày. Bạn có thể chia sẻ một tình huống cụ thể khi sai lệch chứng từ nghiêm trọng đe dọa cả lô hàng, và bạn đã giải quyết việc đó dưới áp lực cực lớn như thế nào không?",
            "vocabulary": [
                {
                    "id": "vocab-i2-1",
                    "word": "discrepancy",
                    "partOfSpeech": "n",
                    "ipa": "/dɪˈskrepənsi/",
                    "meaningVi": "sự sai lệch, bất đồng giữa số liệu thực tế và thông tin ghi trên chứng từ",
                    "synonyms": ["inconsistency (sự không nhất quán)", "mismatch (sự cọc cạch, lệch pha)", "variance (sự chênh lệch)"],
                    "antonyms": ["conformity (sự trùng khớp)", "consistency (tính nhất quán)"],
                    "collocations": [
                        "weight discrepancy: sai lệch trọng lượng hàng hóa",
                        "manifest discrepancy: sai lệch giữa manifest truyền hải quan và thực tế",
                        "resolve a discrepancy: giải quyết và điều chỉnh sự sai lệch"
                    ],
                    "exampleEn": "A major weight discrepancy between the packing list and the verified gross mass (VGM) can halt customs clearance immediately.",
                    "exampleVi": "Sự sai lệch trọng lượng lớn giữa phiếu đóng gói và phiếu xác nhận khối lượng tổng VGM có thể làm đình trệ khâu thông quan ngay lập tức."
                },
                {
                    "id": "vocab-i2-2",
                    "word": "amendment fee",
                    "partOfSpeech": "n phr",
                    "ipa": "/əˈmendmənt fiː/",
                    "meaningVi": "phí chỉnh sửa chứng từ (vận đơn hoặc manifest) sau khi đã quá hạn chốt thông tin",
                    "synonyms": ["correction charge (phí điều chỉnh)", "manifest amendment penalty (phạt sửa manifest)"],
                    "antonyms": [],
                    "collocations": [
                        "incur an amendment fee: phát sinh phí chỉnh sửa chứng từ",
                        "waive the amendment fee: miễn giảm phí chỉnh sửa cho khách hàng",
                        "submit an urgent amendment: nộp yêu cầu chỉnh sửa khẩn cấp"
                    ],
                    "exampleEn": "Because we caught the error before final manifest transmission, we avoided a hefty amendment fee from the carrier.",
                    "exampleVi": "Nhờ phát hiện ra lỗi sai trước thời điểm truyền manifest chính thức, chúng tôi đã tránh được khoản phí phạt chỉnh sửa rất nặng từ hãng tàu."
                },
                {
                    "id": "vocab-i2-3",
                    "word": "demurrage and detention (D&D)",
                    "partOfSpeech": "n phr",
                    "ipa": "/dɪˈmɜːrɪdʒ ənd dɪˈtenʃn/",
                    "meaningVi": "phí phạt lưu bãi cảng (demurrage) và phí phạt lưu vỏ container ngoài cảng quá hạn miễn phí (detention)",
                    "synonyms": ["container storage fee (phí lưu container bãi)", "overstay penalty (phạt lưu quá hạn)"],
                    "antonyms": ["free time (thời gian lưu bãi miễn phí)"],
                    "collocations": [
                        "incur demurrage charges: bị phát sinh phí lưu bãi container",
                        "request additional free time: xin thêm thời gian miễn phí lưu bãi lưu vỏ",
                        "negotiate a detention waiver: đàm phán xin miễn giảm phí phạt lưu vỏ"
                    ],
                    "exampleEn": "If the shipment gets rolled to the next voyage, the client will face thousands of dollars in demurrage and detention.",
                    "exampleVi": "Nếu lô hàng bị rớt lại sang chuyến tàu sau, khách hàng sẽ phải gánh hàng nghìn đô la phí phạt lưu bãi và lưu vỏ container."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "In logistics, high-stakes crises and tight deadlines are everyday reality. Could you share a specific incident where a serious documentation discrepancy threatened a shipment, and how you resolved it under intense pressure?",
                    "textVi": "Trong ngành logistics, các sự cố căng thẳng và hạn chót ngặt nghèo là chuyện diễn ra hàng ngày. Bạn có thể chia sẻ một tình huống cụ thể khi sai lệch chứng từ nghiêm trọng đe dọa cả lô hàng, và bạn đã giải quyết việc đó dưới áp lực cực lớn như thế nào không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "During peak season last year, a major agricultural exporter sent revised packing lists with significant weight discrepancies and mismatched HS codes just two hours before the carrier's hard SI cut-off.",
                    "textVi": "Vào mùa cao điểm năm ngoái, một khách hàng xuất khẩu nông sản lớn gửi lại phiếu đóng gói điều chỉnh với độ sai lệch trọng lượng rất lớn và mã HS code bị lệch chỉ đúng 2 tiếng trước giờ cắt máng SI của hãng tàu."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "Two hours before SI cut-off is extremely dangerous. What was on the line if the deadline was missed?",
                    "textVi": "Cách giờ cắt máng SI có 2 tiếng là cực kỳ nguy hiểm. Rủi ro thực tế sẽ nghiêm trọng ra sao nếu bị trễ hạn chót đó?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "If we missed it, four 40-foot reefer containers would have been rolled over, resulting in spoiled produce and thousands of dollars in demurrage charges. The client was panicking and demanding an immediate solution.",
                    "textVi": "Nếu trễ hạn, 4 container lạnh 40 feet sẽ bị rớt lại bãi, dẫn đến nguy cơ hỏng nông sản và chịu hàng nghìn đô la phí lưu bãi demurrage. Khách hàng lúc đó cực kỳ hoảng loạn và đòi giải quyết ngay lập tức."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "That's a textbook high-pressure crisis. What specific steps did you take to turn it around?",
                    "textVi": "Đúng là một cuộc khủng hoảng áp lực kinh điển. Bạn đã thực hiện các bước cụ thể nào để lật ngược tình thế?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "First, I immediately called the shipper to confirm the exact final figures while calming them down. Next, instead of sending a standard ticket, I called the shipping line's lead document supervisor directly, clearly explained the reefer urgency, and submitted the amended draft with highlighted changes.",
                    "textVi": "Đầu tiên, tôi gọi ngay cho chủ hàng để chốt chính xác con số cuối cùng đồng thời trấn an họ. Tiếp đó, thay vì chỉ gửi email ticket thông thường, tôi gọi thẳng cho anh trưởng nhóm chứng từ của hãng tàu, giải thích tính cấp bách của hàng lạnh và gửi ngay bản dự thảo có tô màu các điểm điều chỉnh."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "Direct verbal escalation often cuts through red tape. Did the shipping line accept the late amendment?",
                    "textVi": "Trực tiếp gọi điện thúc đẩy vấn đề thường giúp vượt qua các thủ tục quan liêu nhanh hơn. Hãng tàu có chấp nhận duyệt chỉnh sửa muộn không bạn?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "Yes! Because of our strong rapport, the supervisor unlocked the portal and approved the revised manifest 15 minutes before cut-off, waiving the emergency amendment fee. The containers loaded smoothly, and the shipper signed an exclusive annual contract with us the following month.",
                    "textVi": "Dạ có! Nhờ mối quan hệ tin cậy trước đó, anh giám sát đã mở lại cổng hệ thống và duyệt manifest sửa đổi trước giờ cắt máng 15 phút, đồng thời miễn luôn phí phạt chỉnh sửa khẩn cấp. Toàn bộ container đã lên tàu êm đẹp, và chủ hàng đó đã ký tiếp hợp đồng độc quyền nguyên năm với chúng tôi vào tháng sau."
                }
            ],
            "suggestedHints": [
                "A key exporter sent revised documents with a weight discrepancy two hours before cut-off.",
                "Four reefer containers were at risk of being rolled over with heavy demurrage fees.",
                "I directly phoned the carrier's lead supervisor to expedite the amendment and waived the penalty."
            ]
        },
        {
            "id": "interview-why-us-closing",
            "order": 3,
            "section": "PHẦN 3: LÝ DO CHUYỂN VIỆC, VĂN HÓA & ĐẶT CÂU HỎI",
            "titleEn": "Why Us, Cultural Fit & Strategic Reverse Inquiries",
            "titleVi": "Lý do nhảy việc tinh tế, Độ phù hợp văn hóa & Đặt câu hỏi cho HR",
            "situation": "Giai đoạn then chốt của phỏng vấn: HR Lead hỏi lý do ứng viên muốn chuyển công tác ('Why leave your current company?'). Ứng viên trả lời thông minh, tập trung vào khát vọng nâng tầm năng lực với mạng lưới toàn cầu và chuyển đổi số chứng từ, tuyệt đối không chê bai sếp hay công ty cũ. Sau đó, khi HR mở lời: 'Do you have any questions for us?', ứng viên đặt 2 câu hỏi chiến lược về văn hóa làm việc và tiêu chí đánh giá KPI thành công trong 6 tháng đầu.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Ms. Clara Vance",
                    "titleEn": "Senior Talent Acquisition Lead",
                    "titleVi": "Trưởng bộ phận Tuyển dụng (HR Lead)",
                    "avatar": "👩‍💼"
                },
                "user": {
                    "id": "user",
                    "name": "Alex",
                    "titleEn": "Experienced CS Docs Specialist",
                    "titleVi": "Chuyên viên CS Docs (Ứng viên)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "You've built a very credible track record in your current role, Alex. What motivates you to seek a new challenge right now, and what made our company stand out to you?",
            "initialMessageVi": "Bạn đã xây dựng được bề dày thành tích rất đáng tin cậy ở vị trí hiện tại rồi Alex. Điều gì thôi thúc bạn tìm kiếm thử thách mới vào lúc này, và điều gì ở công ty chúng tôi đã thu hút bạn?",
            "vocabulary": [
                {
                    "id": "vocab-i3-1",
                    "word": "career advancement",
                    "partOfSpeech": "n phr",
                    "ipa": "/kəˈrɪr ədˈvænsmənt/",
                    "meaningVi": "sự thăng tiến và phát triển nấc thang nghề nghiệp chuyên môn",
                    "synonyms": ["professional growth (phát triển chuyên môn)", "career progression (tiến trình sự nghiệp)"],
                    "antonyms": ["career stagnation (sự dậm chân tại chỗ)", "dead-end job (công việc không có tương lai)"],
                    "collocations": [
                        "seek career advancement: tìm kiếm cơ hội thăng tiến sự nghiệp",
                        "opportunities for advancement: các cơ hội thăng tiến",
                        "long-term career growth: sự phát triển nghề nghiệp lâu dài"
                    ],
                    "exampleEn": "I am seeking career advancement where I can lead complex documentation projects across global trade routes.",
                    "exampleVi": "Tôi đang tìm kiếm cơ hội phát triển sự nghiệp ở nơi mình có thể dẫn dắt các dự án chứng từ phức tạp trên các tuyến thương mại toàn cầu."
                },
                {
                    "id": "vocab-i3-2",
                    "word": "cultural alignment",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈkʌltʃərəl əˈlaɪnmənt/",
                    "meaningVi": "sự tương thích về văn hóa làm việc, phong cách cộng tác và hệ giá trị doanh nghiệp",
                    "synonyms": ["cultural fit (độ phù hợp văn hóa)", "shared core values (chia sẻ giá trị cốt lõi)"],
                    "antonyms": ["cultural clash (xung đột văn hóa)"],
                    "collocations": [
                        "ensure cultural alignment: đảm bảo sự hòa nhập văn hóa",
                        "strong cultural alignment: sự tương thích văn hóa sâu sắc",
                        "thrive through cultural alignment: phát triển mạnh mẽ nhờ sự ăn khớp về văn hóa"
                    ],
                    "exampleEn": "Cultural alignment is essential for me; I perform at my best in environments that champion cross-functional ownership and open feedback.",
                    "exampleVi": "Sự phù hợp về văn hóa rất quan trọng với tôi; tôi phát huy tốt nhất năng lực trong môi trường đề cao tinh thần chủ động phối hợp liên phòng ban và góp ý cởi mở."
                },
                {
                    "id": "vocab-i3-3",
                    "word": "key performance indicator (KPI)",
                    "partOfSpeech": "n phr",
                    "ipa": "/kiː pərˈfɔːrməns ˈɪndɪkeɪtər/",
                    "meaningVi": "chỉ số đo lường hiệu quả công việc then chốt",
                    "synonyms": ["performance metric (thước đo hiệu suất)", "success benchmark (tiêu chuẩn thành công)"],
                    "antonyms": [],
                    "collocations": [
                        "exceed performance KPIs: vượt chỉ tiêu đánh giá KPI",
                        "define operational KPIs: xác định các chỉ số KPI vận hành cụ thể",
                        "track documentation KPIs: theo dõi các chỉ số KPI về độ chính xác và tốc độ chứng từ"
                    ],
                    "exampleEn": "In my previous review, I exceeded all operational KPIs, including turnaround time and customer satisfaction scores.",
                    "exampleVi": "Trong kỳ đánh giá trước, tôi đã vượt toàn bộ các chỉ số KPI vận hành, bao gồm tốc độ xử lý chứng từ và điểm số hài lòng của khách hàng."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "You've built a very credible track record in your current role, Alex. What motivates you to seek a new challenge right now, and what made our company stand out to you?",
                    "textVi": "Bạn đã xây dựng được bề dày thành tích rất đáng tin cậy ở vị trí hiện tại rồi Alex. Điều gì thôi thúc bạn tìm kiếm thử thách mới vào lúc này, và điều gì ở công ty chúng tôi đã thu hút bạn?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "I'm genuinely grateful for the opportunities my current team gave me to build a solid operational foundation. However, our volume is mostly domestic forwarder business. I'm eager to step into a global arena, work with multinational enterprise shippers, and leverage your advanced digital documentation platforms.",
                    "textVi": "Tôi thật sự rất biết ơn những cơ hội mà công ty hiện tại đã trao cho mình để xây dựng một nền tảng vận hành vững chắc. Tuy nhiên, nguồn hàng ở đó chủ yếu là các forwarder nội địa. Tôi khao khát được bước ra môi trường toàn cầu, làm việc với các tập đoàn xuất nhập khẩu đa quốc gia và khai thác hệ thống chuyển đổi số chứng từ tiên tiến của quý công ty."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "That's a very clear and constructive career direction. In our fast-moving environment, cross-departmental collaboration is crucial. How do you adapt when working across sales, pricing, and overseas teams?",
                    "textVi": "Đó là một định hướng sự nghiệp rất rõ ràng và tích cực. Trong môi trường biến động nhanh của chúng tôi, sự phối hợp giữa các phòng ban là cực kỳ cốt lõi. Bạn thích nghi như thế nào khi phải làm việc liên tục giữa sales, đội giá cước pricing và các đại lý nước ngoài?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "I view CS Documentation as the central hub of operations. I make sure sales understands carrier cut-off constraints early, while giving pricing clear visibility on space commitments so everyone stays aligned without friction.",
                    "textVi": "Tôi luôn nhìn nhận bộ phận CS Chứng từ như trung tâm điều phối của toàn bộ quy trình vận hành. Tôi luôn đảm bảo đội sales hiểu rõ các giới hạn về giờ cắt máng của hãng tàu từ sớm, đồng thời cung cấp cho đội pricing thông tin chính xác về tình trạng giữ chỗ, để tất cả cùng nhịp nhàng mà không xảy ra va chạm."
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "That bridge-builder mentality is exactly what our CS department needs. We are nearing the end of our session today. Do you have any questions for me about the role or the team?",
                    "textVi": "Tư duy đóng vai trò cầu nối như vậy chính là điều mà phòng CS chúng tôi đang tìm kiếm. Chúng ta cũng sắp hết giờ cho buổi hôm nay rồi. Bạn có câu hỏi nào muốn dành cho tôi về vị trí này hay đội ngũ của công ty không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "Yes, I'd love to ask: looking ahead, what specific milestones or qualities would define someone who truly excels in this role during their first six months?",
                    "textVi": "Dạ có ạ, tôi rất muốn hỏi: nhìn về phía trước, những cột mốc hoặc phẩm chất cụ thể nào sẽ định nghĩa một người thật sự xuất sắc ở vị trí này trong 6 tháng đầu tiên?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Ms. Clara Vance",
                    "textEn": "Excellent question! We value someone who takes immediate ownership when discrepancies arise and builds dependable trust with both carriers and shippers. We will finalize first-round feedback and contact you within three business days.",
                    "textVi": "Câu hỏi rất sắc sảo! Chúng tôi đánh giá cao người dám nhận trách nhiệm xử lý đến cùng ngay khi có sự cố phát sinh và xây dựng được niềm tin vững chắc với cả hãng tàu lẫn khách hàng. Chúng tôi sẽ tổng hợp kết quả vòng 1 và phản hồi cho bạn trong vòng 3 ngày làm việc tới."
                },
                {
                    "speaker": "user",
                    "roleName": "Alex",
                    "textEn": "That resonates deeply with my core values. Thank you so much for your time and thoughtful insights today, Clara. I look forward to hearing from you!",
                    "textVi": "Điều đó hoàn toàn đồng điệu với giá trị làm việc cốt lõi của tôi. Cảm ơn chị Clara rất nhiều vì đã dành thời gian và chia sẻ những góc nhìn quý báu hôm nay. Tôi rất mong sớm nhận được tin từ chị!"
                }
            ],
            "suggestedHints": [
                "I'm eager to challenge myself with multinational accounts and advanced digital platforms.",
                "I view CS Documentation as the central operational bridge between sales, pricing, and carriers.",
                "What specific milestones would define someone who truly excels in this role during their first six months?"
            ]
        }
    ],
    "appendix": """## 📚 TÀI LIỆU THAM KHẢO CHUYÊN SÂU: PHỎNG VẤN CS DOCS & LOGISTICS

---

### 🌟 1. CÔNG THỨC TRẢ LỜI PHỎNG VẤN HÀNH VI (MÔ HÌNH STAR)
Khi nhà tuyển dụng hỏi: *"Tell me about a time when you handled a crisis/conflict under pressure"*:
- **S - Situation (Ngữ cảnh):** Trình bày ngắn gọn bối cảnh (thời điểm cao điểm, khách hàng nào, tuyến vận chuyển nào).
- **T - Task (Nhiệm vụ):** Mục tiêu then chốt cần giải quyết và cái giá phải trả nếu thất bại (trễ giờ cut-off, rớt hàng, chịu phí Demurrage/Detention hàng nghìn USD).
- **A - Action (Hành động cụ thể):** Bạn đã trực tiếp làm gì (không nói chung chung "chúng tôi"): gọi trực tiếp quản lý hãng tàu, đối chiếu VGM/Packing List, trấn an khách hàng, đưa ra giải pháp khắc phục khẩn cấp.
- **R - Result (Kết quả & Con số):** Kết quả đạt được kèm số liệu tích cực (chứng từ được duyệt trước cut-off 15 phút, hãng tàu miễn phí phạt, khách hàng ký thêm hợp đồng dài hạn).

---

### 💬 2. 25 MẪU CÂU PHẢN XẠ THỰC CHIẾN DÀNH CHO ỨNG VIÊN CS DOCS

#### Nhóm 1: Giới thiệu bản thân & Năng lực vận hành (Pitching Experience)
1. *"I have over three years of dedicated experience in ocean freight customer service and documentation."* (Tôi có hơn 3 năm kinh nghiệm chuyên sâu về CS và chứng từ vận tải đường biển.)
2. *"My primary expertise centers on Transpacific and European trade lanes."* (Chuyên môn chính của tôi tập trung vào các tuyến vận tải xuyên Thái Bình Dương và Châu Âu.)
3. *"On average, I manage a steady volume of 150 TEUs weekly while maintaining a 99% accuracy rate."* (Trung bình tôi quản lý khối lượng đều đặn 150 TEU mỗi tuần và duy trì tỷ lệ chính xác 99%.)
4. *"I take proactive ownership of the entire shipment lifecycle from booking release to final delivery."* (Tôi chủ động làm chủ toàn bộ vòng đời lô hàng từ khi phát hành booking đến lúc giao hàng cuối cùng.)
5. *"I'm highly proficient in issuing House Bills of Lading, filing AMS/ISF, and tracking vessel cut-offs."* (Tôi rất thành thạo việc phát hành House B/L, truyền dữ liệu hải quan AMS/ISF và theo dõi giờ cắt máng tàu.)

#### Nhóm 2: Xử lý sự cố & Đàm phán hãng tàu (Crisis & Carrier Coordination)
6. *"When a critical discrepancy arises, my first instinct is to verify the hard data directly with the shipper."* (Khi có sai lệch nghiêm trọng, phản xạ đầu tiên của tôi là xác thực ngay số liệu gốc với chủ hàng.)
7. *"I immediately escalated the issue to the carrier's lead supervisor via phone rather than waiting on email."* (Tôi lập tức thúc đẩy vấn đề với trưởng nhóm hãng tàu qua điện thoại thay vì ngồi chờ email.)
8. *"We managed to push through an urgent B/L amendment just minutes before the manifest lock."* (Chúng tôi đã kịp hoàn tất việc chỉnh sửa B/L khẩn cấp chỉ vài phút trước khi cổng manifest bị khóa.)
9. *"I successfully negotiated with the carrier to waive the late amendment fee due to extenuating circumstances."* (Tôi đã đàm phán thành công để hãng tàu miễn phí sửa chứng từ muộn nhờ nêu rõ các lý do khách quan.)
10. *"My priority under pressure is mitigating client risk and preventing cargo roll-over at all costs."* (Ưu tiên hàng đầu của tôi dưới áp lực là giảm thiểu rủi ro cho khách và ngăn chặn việc rớt hàng bằng mọi giá.)

#### Nhóm 3: Lý do chuyển việc tinh tế (Professional Career Transition)
11. *"I'm truly grateful for the foundational skills I developed at my previous company."* (Tôi thật sự biết ơn những kỹ năng nền tảng mà mình đã tích lũy được ở công ty trước.)
12. *"I've reached a ceiling in handling domestic forwarder cargo and want to step up to global multinational accounts."* (Tôi đã chạm trần phát triển với các lô hàng forwarder nội địa và muốn nâng tầm lên các tài khoản doanh nghiệp đa quốc gia.)
13. *"I'm looking for a dynamic culture that embraces digital freight forwarding and TMS automation."* (Tôi đang tìm kiếm một môi trường năng động đề cao chuyển đổi số logistics và tự động hóa hệ thống TMS.)
14. *"This move represents a deliberate step toward broadening my supply chain capabilities."* (Bước chuyển này đại diện cho một nỗ lực có chủ đích nhằm mở rộng năng lực chuỗi cung ứng của tôi.)
15. *"I want to contribute my operational discipline to a market leader with expansive worldwide networks."* (Tôi muốn đóng góp tính kỷ luật vận hành của mình cho một doanh nghiệp dẫn đầu có mạng lưới toàn cầu sâu rộng.)

#### Nhóm 4: Đặt câu hỏi chiến lược cho Nhà tuyển dụng (Strategic Reverse Inquiries)
16. *"What key qualities distinguish someone who truly excels in this role within their first six months?"* (Những phẩm chất then chốt nào phân biệt một nhân sự thật sự xuất sắc ở vị trí này trong 6 tháng đầu?)
17. *"How does the documentation team interact with sales and overseas branches during peak shipping seasons?"* (Đội ngũ chứng từ phối hợp như thế nào với phòng sales và các chi nhánh nước ngoài trong mùa cao điểm?)
18. *"What digital platforms or TMS does your department currently rely on for document automation?"* (Bộ phận của quý công ty hiện đang dùng nền tảng số hay hệ thống TMS nào để tự động hóa chứng từ?)
19. *"What are the biggest operational bottlenecks your CS team is currently aiming to overcome?"* (Đâu là những điểm nghẽn vận hành lớn nhất mà đội CS của công ty đang nỗ lực giải quyết?)
20. *"What would be the next steps in your recruitment process following today's conversation?"* (Các bước tiếp theo trong quy trình tuyển dụng sau buổi trò chuyện hôm nay sẽ như thế nào ạ?)

#### Nhóm 5: Survival Fillers & Làm chủ cảm xúc khi phỏng vấn (Interview Poise)
21. *"That's a very insightful question. Allow me a brief moment to structure my thoughts."* (Đó là một câu hỏi rất sâu sắc. Xin phép cho tôi vài giây để sắp xếp lại suy nghĩ.)
22. *"To put it into perspective, handling reefer cargo requires an extra layer of diligence."* (Nói để dễ hình dung, việc xử lý hàng lạnh luôn đòi hỏi mức độ cẩn trọng cao hơn gấp bội.)
23. *"What I took away from that experience was the immense value of transparent communication."* (Điều quý giá nhất tôi rút ra từ bài học đó chính là sức mạnh của sự giao tiếp minh bạch.)
24. *"Looking at it from both the carrier's and shipper's viewpoints allowed us to find middle ground."* (Nhìn nhận vấn đề từ cả góc độ hãng tàu lẫn chủ hàng đã giúp chúng tôi tìm được tiếng nói chung.)
25. *"Thank you for your valuable time today; I'm genuinely excited about the possibility of joining your team."* (Cảm ơn chị vì thời gian quý báu hôm nay; tôi thật sự rất hào hứng với cơ hội được gia nhập đội ngũ của công ty.)

---

### 📋 3. BẢNG THUẬT NGỮ CHUYÊN NGÀNH CS DOCS CỐT LÕI (GLOSSARY)
| Thuật ngữ | Viết tắt | Ý nghĩa chuyên ngành |
| :--- | :--- | :--- |
| **Bill of Lading** | B/L | Vận đơn đường biển do hãng tàu hoặc forwarder phát hành |
| **Shipping Instruction** | SI | Bản hướng dẫn chi tiết của người gửi hàng để lập vận đơn |
| **Verified Gross Mass** | VGM | Phiếu xác nhận khối lượng toàn bộ của container hàng |
| **Cut-off Time / Closing** | Cut-off | Giờ chốt chứng từ và giờ hạ container bãi trước khi xuất tàu |
| **House B/L vs Master B/L** | HBL / MBL | Vận đơn thứ do forwarder cấp vs Vận đơn chủ do hãng tàu cấp |
| **Telex Release / Sea Waybill**| Express | Lệnh giao hàng bằng điện tín / Giấy gửi hàng đường biển không cần B/L gốc |
| **Demurrage & Detention** | D&D | Phí phạt lưu bãi cảng và phí phạt lưu vỏ container ngoài cảng |
| **Roll-over Cargo** | Roll | Hàng bị rớt lại cảng xuất sang chuyến sau do thiếu chỗ hoặc trễ hạn |
| **Transportation Management System** | TMS | Hệ thống phần mềm quản lý và tự động hóa chứng từ vận tải |
| **Automated Manifest System** | AMS | Hệ thống truyền dữ liệu manifest điện tử cho hải quan Mỹ |
"""
}
