# -*- coding: utf-8 -*-
"""Office Operations topic definition (TOEIC Part 3-4 style, A2-B1, general office)."""

OFFICE_DATA = {
    "id": "office",
    "titleEn": "Office Operations",
    "titleVi": "Vận Hành Văn Phòng",
    "icon": "🏢",
    "description": "Luyện giao tiếp vận hành văn phòng hằng ngày theo tình huống và từ vựng TOEIC Part 3–4 (trình độ A2–B1, không chuyên ngành): dời lịch họp & đặt phòng họp, xử lý máy photocopy hỏng & đặt văn phòng phẩm, nhận điện thoại, nhắn lại lời & xác nhận lịch hẹn.",
    "scenarios": [
        {
            "id": "office-freetalk",
            "order": 0,
            "section": "🌟 THỰC CHIẾN TỰ DO (OPEN ROLEPLAY)",
            "titleEn": "Office Operations Free Talk (Không Giới Hạn)",
            "titleVi": "Thực chiến vận hành văn phòng tự do",
            "situation": "Phòng thực chiến tự do: AI đóng vai Quản lý văn phòng (Office Manager). Bạn là Nhân viên (Employee) có thể trao đổi về việc dời lịch họp, đặt phòng họp, báo hỏng máy photocopy, đặt văn phòng phẩm hoặc xử lý cuộc gọi và lịch hẹn.",
            "isFreeTalk": True,
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Office Manager",
                    "titleEn": "Office Manager",
                    "titleVi": "Quản lý văn phòng",
                    "avatar": "🏢"
                },
                "user": {
                    "id": "user",
                    "name": "Employee",
                    "titleEn": "Employee",
                    "titleVi": "Nhân viên (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Good morning! How are things going today? Do you need help with any office arrangements?",
            "initialMessageVi": "Chào buổi sáng! Hôm nay công việc thế nào? Bạn có cần hỗ trợ sắp xếp việc gì ở văn phòng không?",
            "vocabulary": [
                {
                    "id": "vocab-of0-1",
                    "word": "reschedule",
                    "partOfSpeech": "v",
                    "ipa": "/ˌriːˈskedʒuːl/",
                    "meaningVi": "dời lịch, sắp xếp lại lịch",
                    "synonyms": ["postpone (hoãn lại)"],
                    "antonyms": ["cancel (hủy bỏ)"],
                    "collocations": [
                        "reschedule a meeting: dời lịch cuộc họp",
                        "reschedule for Friday: dời sang thứ Sáu"
                    ],
                    "exampleEn": "Can we reschedule our team meeting to tomorrow afternoon?",
                    "exampleVi": "Chúng ta có thể dời cuộc họp nhóm sang chiều mai được không?"
                },
                {
                    "id": "vocab-of0-2",
                    "word": "out of order",
                    "partOfSpeech": "adj phr",
                    "ipa": "/ˌaʊt əv ˈɔːrdər/",
                    "meaningVi": "bị hỏng, không hoạt động",
                    "synonyms": ["broken (bị hỏng)"],
                    "antonyms": ["working (đang hoạt động)"],
                    "collocations": [
                        "be out of order: bị hỏng",
                        "put up an out-of-order sign: dán biển báo hỏng"
                    ],
                    "exampleEn": "The photocopier on the second floor is out of order.",
                    "exampleVi": "Máy photocopy ở tầng hai đang bị hỏng."
                },
                {
                    "id": "vocab-of0-3",
                    "word": "take a message",
                    "partOfSpeech": "v phr",
                    "ipa": "/teɪk ə ˈmesɪdʒ/",
                    "meaningVi": "ghi lại lời nhắn",
                    "synonyms": ["leave a message (để lại lời nhắn)"],
                    "antonyms": [],
                    "collocations": [
                        "take a phone message: ghi lại lời nhắn qua điện thoại",
                        "take a message for someone: nhắn lại giúp ai đó"
                    ],
                    "exampleEn": "He's in a meeting right now. May I take a message?",
                    "exampleVi": "Anh ấy đang họp rồi ạ. Tôi có thể ghi lại lời nhắn không?"
                }
            ],
            "sampleDialogue": [],
            "suggestedHints": [
                "Hi! Could we reschedule the 2 PM meeting to tomorrow morning?",
                "Is Conference Room B available at 10 AM?",
                "The photocopier is out of order—there's a paper jam.",
                "We're running low on ink cartridges and A4 paper.",
                "Mr. Tanaka called earlier. Could you confirm his appointment?"
            ]
        },
        {
            "id": "office-meeting-room",
            "order": 1,
            "section": "📅 Dời Lịch Họp & Đặt Phòng Họp (Rescheduling a Meeting & Booking a Conference Room)",
            "titleEn": "Rescheduling a Meeting & Booking a Conference Room",
            "titleVi": "Dời lịch họp & đặt phòng họp",
            "situation": "Nhân viên trao đổi với Quản lý văn phòng để dời lịch cuộc họp dự án, kiểm tra phòng họp trống có máy chiếu, và cập nhật chương trình họp cho các thành viên tham dự.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Office Manager",
                    "titleEn": "Office Manager",
                    "titleVi": "Quản lý văn phòng",
                    "avatar": "🏢"
                },
                "user": {
                    "id": "user",
                    "name": "Employee",
                    "titleEn": "Employee",
                    "titleVi": "Nhân viên (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hi! I heard you wanted to talk about this afternoon's project meeting. Is everything okay?",
            "initialMessageVi": "Chào bạn! Tôi nghe nói bạn muốn trao đổi về cuộc họp dự án chiều nay. Mọi thứ ổn cả chứ?",
            "vocabulary": [
                {
                    "id": "vocab-of1-1",
                    "word": "reschedule",
                    "partOfSpeech": "v",
                    "ipa": "/ˌriːˈskedʒuːl/",
                    "meaningVi": "dời lịch, sắp xếp lại lịch",
                    "synonyms": ["rearrange (sắp xếp lại)"],
                    "antonyms": ["keep on schedule (giữ đúng lịch)"],
                    "collocations": [
                        "reschedule a meeting: dời lịch họp",
                        "reschedule for next week: dời sang tuần tới"
                    ],
                    "exampleEn": "We need to reschedule the client call for Thursday.",
                    "exampleVi": "Chúng ta cần dời cuộc gọi với khách hàng sang thứ Năm."
                },
                {
                    "id": "vocab-of1-2",
                    "word": "postpone",
                    "partOfSpeech": "v",
                    "ipa": "/poʊstˈpoʊn/",
                    "meaningVi": "hoãn lại",
                    "synonyms": ["delay (trì hoãn)"],
                    "antonyms": ["bring forward (đẩy lên sớm hơn)"],
                    "collocations": [
                        "postpone until tomorrow: hoãn đến ngày mai",
                        "postpone the event: hoãn sự kiện"
                    ],
                    "exampleEn": "Let's postpone the meeting until 10 AM tomorrow.",
                    "exampleVi": "Hãy hoãn cuộc họp đến 10 giờ sáng mai nhé."
                },
                {
                    "id": "vocab-of1-3",
                    "word": "conference room",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈkɑːnfərəns ruːm/",
                    "meaningVi": "phòng họp",
                    "synonyms": ["meeting room (phòng họp)"],
                    "antonyms": [],
                    "collocations": [
                        "book a conference room: đặt phòng họp",
                        "a large conference room: phòng họp lớn"
                    ],
                    "exampleEn": "I booked Conference Room A for our morning briefing.",
                    "exampleVi": "Tôi đã đặt Phòng họp A cho buổi họp ngắn sáng nay."
                },
                {
                    "id": "vocab-of1-4",
                    "word": "available",
                    "partOfSpeech": "adj",
                    "ipa": "/əˈveɪləbəl/",
                    "meaningVi": "còn trống, sẵn có",
                    "synonyms": ["free (trống)"],
                    "antonyms": ["booked (đã được đặt)"],
                    "collocations": [
                        "be available at 10 AM: còn trống lúc 10 giờ sáng",
                        "check what's available: kiểm tra xem còn gì trống"
                    ],
                    "exampleEn": "Is the small meeting room available after lunch?",
                    "exampleVi": "Phòng họp nhỏ có trống sau giờ ăn trưa không?"
                },
                {
                    "id": "vocab-of1-5",
                    "word": "projector",
                    "partOfSpeech": "n",
                    "ipa": "/prəˈdʒektər/",
                    "meaningVi": "máy chiếu",
                    "synonyms": [],
                    "antonyms": [],
                    "collocations": [
                        "set up the projector: lắp đặt/mở máy chiếu",
                        "connect to the projector: kết nối với máy chiếu"
                    ],
                    "exampleEn": "Does that room have a working projector?",
                    "exampleVi": "Phòng đó có máy chiếu hoạt động tốt không?"
                },
                {
                    "id": "vocab-of1-6",
                    "word": "agenda",
                    "partOfSpeech": "n",
                    "ipa": "/əˈdʒendə/",
                    "meaningVi": "chương trình nghị sự, nội dung cuộc họp",
                    "synonyms": ["schedule (lịch trình)"],
                    "antonyms": [],
                    "collocations": [
                        "send out the agenda: gửi chương trình họp",
                        "first item on the agenda: mục đầu tiên trong chương trình họp"
                    ],
                    "exampleEn": "I'll email the updated agenda to everyone.",
                    "exampleVi": "Tôi sẽ gửi email chương trình họp mới cho mọi người."
                },
                {
                    "id": "vocab-of1-7",
                    "word": "attendee",
                    "partOfSpeech": "n",
                    "ipa": "/əˌtenˈdiː/",
                    "meaningVi": "người tham dự",
                    "synonyms": ["participant (người tham gia)"],
                    "antonyms": ["absentee (người vắng mặt)"],
                    "collocations": [
                        "all attendees: tất cả người tham dự",
                        "notify the attendees: thông báo cho người tham dự"
                    ],
                    "exampleEn": "Please make sure all attendees get the new time.",
                    "exampleVi": "Vui lòng đảm bảo tất cả người tham dự đều nhận được giờ mới."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Office Manager",
                    "textEn": "Hi! I heard you wanted to talk about this afternoon's project meeting. Is everything okay?",
                    "textVi": "Chào bạn! Tôi nghe nói bạn muốn trao đổi về cuộc họp dự án chiều nay. Mọi thứ ổn cả chứ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Actually, two team members are out sick, so we need to reschedule it for tomorrow morning.",
                    "textVi": "Thật ra có hai thành viên bị ốm nghỉ hôm nay, nên mình cần dời lịch họp sang sáng mai ạ."
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Manager",
                    "textEn": "No problem at all. Let's postpone it until 10 AM tomorrow. Do you need a big room?",
                    "textVi": "Không vấn đề gì đâu. Vậy mình hoãn đến 10 giờ sáng mai nhé. Bạn có cần phòng lớn không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Yes, there are eight of us. Is Conference Room B available at 10?",
                    "textVi": "Dạ có, nhóm mình có tám người. Phòng họp B có còn trống lúc 10 giờ không ạ?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Manager",
                    "textEn": "Let me check the calendar... Yes, it's completely free! I'll book it for you right now.",
                    "textVi": "Để tôi xem lịch đã... Có, phòng đó hoàn toàn trống! Tôi sẽ đặt ngay cho bạn."
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Awesome, thanks! Does it have a projector? We have slides to show.",
                    "textVi": "Tuyệt quá, cảm ơn anh/chị! Phòng đó có máy chiếu không ạ? Tụi em có slide cần trình chiếu."
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Manager",
                    "textEn": "Yes, there's a new projector and a whiteboard in there. Anything else you need?",
                    "textVi": "Có chứ, trong đó có máy chiếu mới và bảng trắng luôn. Bạn còn cần gì nữa không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "That's great. I'll update the agenda and send it out this afternoon.",
                    "textVi": "Thế là ổn rồi ạ. Chiều nay em sẽ cập nhật lại chương trình họp rồi gửi đi."
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Manager",
                    "textEn": "Sounds good. Just make sure you notify all the attendees about the room change too.",
                    "textVi": "Nghe hợp lý đấy. Nhớ thông báo cho tất cả người tham dự về việc đổi phòng nữa nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Will do! Thanks so much for your help.",
                    "textVi": "Dạ vâng, em sẽ làm ngay! Cảm ơn anh/chị nhiều ạ."
                }
            ],
            "suggestedHints": [
                "We need to reschedule the meeting for tomorrow morning.",
                "Is Conference Room B available at 10 AM?",
                "Does that room have a working projector?",
                "I'll update the agenda and email it out.",
                "I'll notify all the attendees right away."
            ]
        },
        {
            "id": "office-copier-supplies",
            "order": 2,
            "section": "🖨️ Máy Photocopy Hỏng & Đặt Văn Phòng Phẩm (Photocopier Breakdown & Ordering Supplies)",
            "titleEn": "Photocopier Breakdown & Ordering Office Supplies",
            "titleVi": "Máy photocopy hỏng & đặt văn phòng phẩm",
            "situation": "Nhân viên báo với Trợ lý hành chính văn phòng về việc máy photocopy bị kẹt giấy và hỏng, cần gọi kỹ thuật viên; đồng thời báo sắp hết hộp mực và văn phòng phẩm để đặt hàng bổ sung.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Office Admin Assistant",
                    "titleEn": "Office Admin Assistant",
                    "titleVi": "Trợ lý hành chính",
                    "avatar": "🖨️"
                },
                "user": {
                    "id": "user",
                    "name": "Employee",
                    "titleEn": "Employee",
                    "titleVi": "Nhân viên (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hey! You look a bit stressed. Is there an issue with the office equipment?",
            "initialMessageVi": "Chào bạn! Trông bạn hơi căng thẳng. Thiết bị văn phòng có vấn đề gì à?",
            "vocabulary": [
                {
                    "id": "vocab-of2-1",
                    "word": "photocopier",
                    "partOfSpeech": "n",
                    "ipa": "/ˈfoʊtoʊkɑːpiər/",
                    "meaningVi": "máy photocopy",
                    "synonyms": ["copier (máy photo)"],
                    "antonyms": [],
                    "collocations": [
                        "use the photocopier: dùng máy photocopy",
                        "fix the photocopier: sửa máy photocopy"
                    ],
                    "exampleEn": "The photocopier near the reception desk stopped working.",
                    "exampleVi": "Máy photocopy gần quầy lễ tân ngừng hoạt động rồi."
                },
                {
                    "id": "vocab-of2-2",
                    "word": "out of order",
                    "partOfSpeech": "adj phr",
                    "ipa": "/ˌaʊt əv ˈɔːrdər/",
                    "meaningVi": "bị hỏng, không hoạt động",
                    "synonyms": ["broken down (bị hư)"],
                    "antonyms": ["in working order (hoạt động bình thường)"],
                    "collocations": [
                        "be out of order: bị hỏng",
                        "temporarily out of order: tạm thời ngừng hoạt động"
                    ],
                    "exampleEn": "Sorry, the main printer is out of order today.",
                    "exampleVi": "Xin lỗi, máy in chính hôm nay bị hỏng rồi."
                },
                {
                    "id": "vocab-of2-3",
                    "word": "paper jam",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈpeɪpər dʒæm/",
                    "meaningVi": "kẹt giấy",
                    "synonyms": [],
                    "antonyms": [],
                    "collocations": [
                        "clear a paper jam: gỡ giấy bị kẹt",
                        "have a paper jam: bị kẹt giấy"
                    ],
                    "exampleEn": "There's a bad paper jam inside tray two.",
                    "exampleVi": "Có một lỗi kẹt giấy khá nặng ở khay số hai."
                },
                {
                    "id": "vocab-of2-4",
                    "word": "technician",
                    "partOfSpeech": "n",
                    "ipa": "/tekˈnɪʃən/",
                    "meaningVi": "kỹ thuật viên",
                    "synonyms": ["repair person (thợ sửa chữa)"],
                    "antonyms": [],
                    "collocations": [
                        "call a technician: gọi kỹ thuật viên",
                        "wait for the technician: đợi kỹ thuật viên"
                    ],
                    "exampleEn": "We called a technician to inspect the machine.",
                    "exampleVi": "Chúng tôi đã gọi kỹ thuật viên đến kiểm tra máy."
                },
                {
                    "id": "vocab-of2-5",
                    "word": "ink cartridge",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈɪŋk ˈkɑːrtrɪdʒ/",
                    "meaningVi": "hộp mực in",
                    "synonyms": ["toner (mực máy in/photo)"],
                    "antonyms": [],
                    "collocations": [
                        "replace the ink cartridge: thay hộp mực",
                        "spare ink cartridge: hộp mực dự phòng"
                    ],
                    "exampleEn": "We need to replace the black ink cartridge.",
                    "exampleVi": "Chúng ta cần thay hộp mực đen."
                },
                {
                    "id": "vocab-of2-6",
                    "word": "office supplies",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈɔːfɪs səˈplaɪz/",
                    "meaningVi": "văn phòng phẩm",
                    "synonyms": ["stationery (đồ dùng văn phòng)"],
                    "antonyms": [],
                    "collocations": [
                        "order office supplies: đặt văn phòng phẩm",
                        "run low on office supplies: sắp hết văn phòng phẩm"
                    ],
                    "exampleEn": "I'm checking our office supplies before Friday.",
                    "exampleVi": "Tôi đang kiểm tra văn phòng phẩm trước thứ Sáu."
                },
                {
                    "id": "vocab-of2-7",
                    "word": "place an order",
                    "partOfSpeech": "v phr",
                    "ipa": "/pleɪs ən ˈɔːrdər/",
                    "meaningVi": "đặt hàng",
                    "synonyms": ["order (đặt mua)"],
                    "antonyms": ["cancel an order (hủy đơn hàng)"],
                    "collocations": [
                        "place an order online: đặt hàng trực tuyến",
                        "place an order for paper: đặt mua giấy"
                    ],
                    "exampleEn": "Could you place an order for more A4 paper?",
                    "exampleVi": "Bạn đặt thêm giấy A4 giúp tôi được không?"
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Office Admin Assistant",
                    "textEn": "Hey! You look a bit stressed. Is there an issue with the office equipment?",
                    "textVi": "Chào bạn! Trông bạn hơi căng thẳng. Thiết bị văn phòng có vấn đề gì à?"
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Yeah, the photocopier on our floor is out of order again. I think it has a bad paper jam.",
                    "textVi": "Ừ, máy photocopy ở tầng mình lại hỏng nữa rồi. Hình như bị kẹt giấy nặng lắm."
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Admin Assistant",
                    "textEn": "Oh no, not again! Did you try opening the side door to clear it?",
                    "textVi": "Ôi không, lại nữa à! Bạn đã thử mở cửa bên hông ra gỡ chưa?"
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "I did, but the paper is stuck deep inside. Should we call a technician?",
                    "textVi": "Mình thử rồi mà giấy kẹt sâu bên trong quá. Mình gọi kỹ thuật viên nhé?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Admin Assistant",
                    "textEn": "Definitely. I'll call the repair company right away. You can use the printer on the third floor for now.",
                    "textVi": "Chắc chắn rồi. Mình sẽ gọi bên sửa chữa ngay. Tạm thời bạn dùng máy in ở tầng ba nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Thanks! Oh, while I'm here, we're also out of black ink cartridges.",
                    "textVi": "Cảm ơn nhé! À nhân tiện, chỗ mình cũng hết hộp mực đen rồi."
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Admin Assistant",
                    "textEn": "Got it. Do we need any other office supplies? Maybe A4 paper or pens?",
                    "textVi": "Mình nhớ rồi. Mình có cần thêm văn phòng phẩm nào khác không? Giấy A4 hay bút chẳng hạn?"
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Yes, please! We're running low on A4 paper and sticky notes.",
                    "textVi": "Có chứ! Mình đang sắp hết giấy A4 với giấy ghi chú."
                },
                {
                    "speaker": "ai",
                    "roleName": "Office Admin Assistant",
                    "textEn": "Alright, I'll place an order this afternoon so everything arrives by Thursday.",
                    "textVi": "Okie, chiều nay mình sẽ đặt hàng để thứ Năm mọi thứ về tới nơi."
                },
                {
                    "speaker": "user",
                    "roleName": "Employee",
                    "textEn": "Perfect, thank you so much!",
                    "textVi": "Tuyệt vời, cảm ơn bạn nhiều nhé!"
                }
            ],
            "suggestedHints": [
                "The photocopier is out of order.",
                "There's a bad paper jam inside.",
                "Should we call a technician?",
                "We're running low on ink cartridges and office supplies.",
                "Could you place an order for A4 paper?"
            ]
        },
        {
            "id": "office-phone-message",
            "order": 3,
            "section": "📞 Nhận Điện Thoại, Nhắn Lại Lời & Xác Nhận Lịch Hẹn (Phone Message & Appointment)",
            "titleEn": "Taking a Phone Message & Confirming an Appointment",
            "titleVi": "Nhận điện thoại, nhắn lại lời & xác nhận lịch hẹn",
            "situation": "Khách hàng (Mr. Tanaka) gọi đến văn phòng muốn gặp Trưởng phòng nhưng ông ấy đang bận họp. Lễ tân / Nhân viên giữ máy, kiểm tra số máy lẻ, ghi lại lời nhắn và xác nhận lại lịch hẹn ngày mai.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Mr. Tanaka",
                    "titleEn": "Client Caller",
                    "titleVi": "Khách hàng gọi đến",
                    "avatar": "📞"
                },
                "user": {
                    "id": "user",
                    "name": "Receptionist / Employee",
                    "titleEn": "Receptionist / Employee",
                    "titleVi": "Lễ tân / Nhân viên (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hello, this is Kenji Tanaka calling from Pacific Trading. May I speak with Mr. Lee, please?",
            "initialMessageVi": "Xin chào, tôi là Kenji Tanaka gọi từ công ty Pacific Trading. Cho tôi nói chuyện với ông Lee được không?",
            "vocabulary": [
                {
                    "id": "vocab-of3-1",
                    "word": "take a message",
                    "partOfSpeech": "v phr",
                    "ipa": "/teɪk ə ˈmesɪdʒ/",
                    "meaningVi": "ghi lại lời nhắn",
                    "synonyms": ["write down a message (viết lại lời nhắn)"],
                    "antonyms": [],
                    "collocations": [
                        "take a message for him: ghi lại lời nhắn cho anh ấy",
                        "may I take a message: tôi có thể ghi lại lời nhắn không"
                    ],
                    "exampleEn": "She's not at her desk. Can I take a message?",
                    "exampleVi": "Cô ấy không có ở bàn làm việc. Tôi có thể ghi lại lời nhắn không?"
                },
                {
                    "id": "vocab-of3-2",
                    "word": "extension",
                    "partOfSpeech": "n",
                    "ipa": "/ɪkˈstenʃən/",
                    "meaningVi": "số máy lẻ (nội bộ)",
                    "synonyms": ["ext. (viết tắt số máy lẻ)"],
                    "antonyms": [],
                    "collocations": [
                        "extension 204: số máy lẻ 204",
                        "dial an extension: bấm số máy lẻ"
                    ],
                    "exampleEn": "You can reach me at extension 305.",
                    "exampleVi": "Bạn có thể gọi cho tôi qua số máy lẻ 305."
                },
                {
                    "id": "vocab-of3-3",
                    "word": "call back",
                    "partOfSpeech": "phr v",
                    "ipa": "/kɔːl bæk/",
                    "meaningVi": "gọi lại",
                    "synonyms": ["return a call (gọi lại)"],
                    "antonyms": [],
                    "collocations": [
                        "call you back later: gọi lại cho bạn sau",
                        "ask him to call back: nhờ anh ấy gọi lại"
                    ],
                    "exampleEn": "I'll ask Mr. Lee to call you back as soon as he's free.",
                    "exampleVi": "Tôi sẽ nhờ ông Lee gọi lại cho ông ngay khi ông ấy rảnh."
                },
                {
                    "id": "vocab-of3-4",
                    "word": "put you through",
                    "partOfSpeech": "v phr",
                    "ipa": "/pʊt juː θruː/",
                    "meaningVi": "nối máy cho bạn",
                    "synonyms": ["transfer your call (chuyển cuộc gọi)"],
                    "antonyms": [],
                    "collocations": [
                        "put you through to sales: nối máy cho bạn sang bộ phận kinh doanh",
                        "put someone through: nối máy cho ai đó"
                    ],
                    "exampleEn": "One moment, I'll put you through to his assistant.",
                    "exampleVi": "Chờ một chút, tôi sẽ nối máy cho bạn sang trợ lý của ông ấy."
                },
                {
                    "id": "vocab-of3-5",
                    "word": "hold the line",
                    "partOfSpeech": "v phr",
                    "ipa": "/hoʊld ðə laɪn/",
                    "meaningVi": "giữ máy",
                    "synonyms": ["stay on the line (giữ máy)"],
                    "antonyms": ["hang up (cúp máy)"],
                    "collocations": [
                        "please hold the line: vui lòng giữ máy",
                        "hold the line for a moment: giữ máy một lát"
                    ],
                    "exampleEn": "Please hold the line while I check his schedule.",
                    "exampleVi": "Vui lòng giữ máy trong khi tôi kiểm tra lịch của ông ấy."
                },
                {
                    "id": "vocab-of3-6",
                    "word": "confirm",
                    "partOfSpeech": "v",
                    "ipa": "/kənˈfɜːrm/",
                    "meaningVi": "xác nhận",
                    "synonyms": ["verify (xác minh)"],
                    "antonyms": ["cancel (hủy bỏ)"],
                    "collocations": [
                        "confirm an appointment: xác nhận lịch hẹn",
                        "confirm the time: xác nhận thời gian"
                    ],
                    "exampleEn": "I'm calling to confirm our meeting tomorrow.",
                    "exampleVi": "Tôi gọi để xác nhận cuộc họp ngày mai của chúng ta."
                },
                {
                    "id": "vocab-of3-7",
                    "word": "appointment",
                    "partOfSpeech": "n",
                    "ipa": "/əˈpɔɪntmənt/",
                    "meaningVi": "lịch hẹn, cuộc hẹn",
                    "synonyms": ["meeting (cuộc họp)"],
                    "antonyms": [],
                    "collocations": [
                        "make an appointment: đặt lịch hẹn",
                        "have an appointment at 2 PM: có lịch hẹn lúc 2 giờ chiều"
                    ],
                    "exampleEn": "Your appointment is set for 2 PM on Friday.",
                    "exampleVi": "Lịch hẹn của ông được xếp vào 2 giờ chiều thứ Sáu."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Mr. Tanaka",
                    "textEn": "Hello, this is Kenji Tanaka calling from Pacific Trading. May I speak with Mr. Lee, please?",
                    "textVi": "Xin chào, tôi là Kenji Tanaka gọi từ công ty Pacific Trading. Cho tôi nói chuyện với ông Lee được không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Receptionist / Employee",
                    "textEn": "Good morning, Mr. Tanaka! Please hold the line for a moment while I check if he's at his desk.",
                    "textVi": "Chào buổi sáng ông Tanaka! Ông vui lòng giữ máy một lát để tôi kiểm tra xem ông ấy có ở bàn làm việc không nhé."
                },
                {
                    "speaker": "ai",
                    "roleName": "Mr. Tanaka",
                    "textEn": "Sure, no problem. Thank you.",
                    "textVi": "Được, không sao đâu. Cảm ơn cô/anh."
                },
                {
                    "speaker": "user",
                    "roleName": "Receptionist / Employee",
                    "textEn": "Thank you for waiting. I'm sorry, Mr. Lee is in a meeting right now. Would you like me to put you through to his assistant, or may I take a message?",
                    "textVi": "Cảm ơn ông đã chờ. Rất tiếc là ông Lee đang họp rồi ạ. Ông có muốn tôi nối máy sang trợ lý của ông ấy không, hay tôi có thể ghi lại lời nhắn?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Mr. Tanaka",
                    "textEn": "Oh, you can just take a message. I'm calling to confirm our appointment for tomorrow at 2 PM.",
                    "textVi": "Ồ, cô/anh cứ ghi lại lời nhắn giúp tôi nhé. Tôi gọi để xác nhận lịch hẹn ngày mai lúc 2 giờ chiều."
                },
                {
                    "speaker": "user",
                    "roleName": "Receptionist / Employee",
                    "textEn": "Got it—confirming tomorrow's 2 PM appointment. Should I ask him to call you back?",
                    "textVi": "Tôi đã ghi nhận—xác nhận lịch hẹn 2 giờ chiều mai. Tôi có cần nhờ ông ấy gọi lại cho ông không ạ?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Mr. Tanaka",
                    "textEn": "Yes, please, if anything changes. He can reach me at 555-0192, extension 204.",
                    "textVi": "Vâng, nhờ cô/anh nhé, nếu có gì thay đổi. Ông ấy có thể gọi cho tôi qua số 555-0192, máy lẻ 204."
                },
                {
                    "speaker": "user",
                    "roleName": "Receptionist / Employee",
                    "textEn": "Let me repeat that: 555-0192, extension 204. I'll make sure Mr. Lee gets this right after his meeting.",
                    "textVi": "Để tôi đọc lại ạ: 555-0192, số máy lẻ 204. Tôi sẽ chuyển lời ngay cho ông Lee sau khi ông ấy họp xong."
                },
                {
                    "speaker": "ai",
                    "roleName": "Mr. Tanaka",
                    "textEn": "That's right. Thank you very much for your help!",
                    "textVi": "Đúng rồi. Cảm ơn cô/anh rất nhiều nhé!"
                },
                {
                    "speaker": "user",
                    "roleName": "Receptionist / Employee",
                    "textEn": "You're welcome, Mr. Tanaka. Have a great day!",
                    "textVi": "Không có gì đâu ông Tanaka. Chúc ông một ngày tốt lành!"
                }
            ],
            "suggestedHints": [
                "Please hold the line for a moment.",
                "Would you like me to put you through to his assistant?",
                "May I take a message for him?",
                "I'll ask him to call you back at extension 204.",
                "Let me confirm your appointment for tomorrow at 2 PM."
            ]
        }
    ],
    "appendix": """## 📚 PHỤ LỤC TỔNG HỢP CỤM TỪ VỰNG TOEIC VẬN HÀNH VĂN PHÒNG (OFFICE OPERATIONS PHRASES)

--- PHẦN 1: DỜI LỊCH HỌP & ĐẶT PHÒNG HỌP (MEETINGS & ROOMS) ---

1. Can we reschedule the meeting for tomorrow morning?
   - Chúng ta có thể dời lịch họp sang sáng mai được không?

2. Let's postpone it until 10 AM.
   - Hãy hoãn cuộc họp đến 10 giờ sáng nhé.

3. Is Conference Room B available at 10?
   - Phòng họp B có còn trống lúc 10 giờ không?

4. Does that room have a working projector?
   - Phòng đó có máy chiếu hoạt động tốt không?

5. I'll update the agenda and notify all attendees.
   - Tôi sẽ cập nhật chương trình họp và thông báo cho tất cả người tham dự.


--- PHẦN 2: MÁY PHOTOCOPY & ĐẶT VĂN PHÒNG PHẨM (EQUIPMENT & SUPPLIES) ---

1. The photocopier is out of order.
   - Máy photocopy đang bị hỏng.

2. There's a bad paper jam inside.
   - Bên trong bị kẹt giấy nặng.

3. Should we call a technician?
   - Chúng ta có nên gọi kỹ thuật viên không?

4. We're running low on ink cartridges and office supplies.
   - Chúng ta đang sắp hết hộp mực và văn phòng phẩm.

5. I'll place an order for A4 paper this afternoon.
   - Chiều nay tôi sẽ đặt hàng giấy A4.


--- PHẦN 3: NHẬN ĐIỆN THOẠI & XÁC NHẬN LỊCH HẸN (PHONE & APPOINTMENTS) ---

1. Please hold the line for a moment.
   - Vui lòng giữ máy một lát.

2. Would you like me to put you through to his assistant?
   - Ông/bà có muốn tôi nối máy sang trợ lý của ông ấy không?

3. May I take a message?
   - Tôi có thể ghi lại lời nhắn không?

4. You can reach me at extension 204.
   - Ông/bà có thể gọi cho tôi qua số máy lẻ 204.

5. I'll ask him to call you back.
   - Tôi sẽ nhờ ông ấy gọi lại cho ông/bà.

6. I'm calling to confirm our appointment for tomorrow at 2 PM.
   - Tôi gọi để xác nhận lịch hẹn ngày mai lúc 2 giờ chiều.
"""
}
