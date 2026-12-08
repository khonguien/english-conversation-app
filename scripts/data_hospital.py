# -*- coding: utf-8 -*-
"""Hospital & Clinic topic definition (A2-B1 Practical, Patient & Visitor perspective)."""

HOSPITAL_DATA = {
    "id": "hospital",
    "titleEn": "At the Hospital",
    "titleVi": "Tại Bệnh Viện & Phòng Khám",
    "icon": "🏥",
    "description": "Luyện giao tiếp tiếng Anh thực tế tại bệnh viện & phòng khám: làm thủ tục tiếp tân, điền phiếu khai y tế, mô tả triệu chứng (đau dạ dày, cảm cúm, ho kéo dài, thiếu máu), nhận đơn thuốc và thanh toán bảo hiểm tại quầy dược.",
    "scenarios": [
        {
            "id": "hospital-freetalk",
            "order": 0,
            "section": "🌟 THỰC CHIẾN TỰ DO (OPEN ROLEPLAY)",
            "titleEn": "Hospital Free Talk (Khám Bệnh Tự Do)",
            "titleVi": "Thực chiến khám bệnh tự do với Bác sĩ",
            "situation": "Phòng khám thực chiến tự do: AI đóng vai Bác sĩ Đa khoa Dr. Sarah Chen (General Practitioner). Bạn đóng vai Bệnh nhân và có thể tự do trình bày bất kỳ triệu chứng nào — từ đau dạ dày (stomachache/gastritis), cảm cúm (flu), ho kéo dài (persistent cough) đến hoa mắt chóng mặt do thiếu máu (anemia) — cũng như hỏi về xét nghiệm máu, đơn thuốc và cách kiêng khem.",
            "isFreeTalk": True,
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Dr. Sarah Chen",
                    "titleEn": "General Practitioner",
                    "titleVi": "Bác sĩ Đa khoa (Dr. Sarah Chen)",
                    "avatar": "🩺"
                },
                "user": {
                    "id": "user",
                    "name": "Patient",
                    "titleEn": "Patient",
                    "titleVi": "Bệnh nhân (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hello! I'm Dr. Sarah Chen. Please have a seat. What brings you in to see me today?",
            "initialMessageVi": "Chào bạn! Tôi là Bác sĩ Sarah Chen. Mời bạn ngồi. Hôm nay bạn gặp vấn đề sức khỏe gì cần tôi kiểm tra vậy?",
            "vocabulary": [
                {
                    "id": "vocab-hp0-1",
                    "word": "symptom",
                    "partOfSpeech": "n",
                    "ipa": "/ˈsɪmptəm/",
                    "meaningVi": "triệu chứng (bệnh)",
                    "synonyms": ["sign (dấu hiệu)", "indication (biểu hiện)"],
                    "antonyms": [],
                    "collocations": [
                        "describe your symptoms: mô tả các triệu chứng của bạn",
                        "common flu symptoms: các triệu chứng cảm cúm thường gặp",
                        "relieve symptoms: làm dịu các triệu chứng"
                    ],
                    "exampleEn": "Could you describe your main symptoms and when they started?",
                    "exampleVi": "Bạn có thể mô tả các triệu chứng chính và thời điểm chúng bắt đầu không?"
                },
                {
                    "id": "vocab-hp0-2",
                    "word": "prescription",
                    "partOfSpeech": "n",
                    "ipa": "/prɪˈskrɪpʃn/",
                    "meaningVi": "đơn thuốc (do bác sĩ kê)",
                    "synonyms": ["doctor's order (chỉ định của bác sĩ)"],
                    "antonyms": ["over-the-counter (thuốc mua không cần đơn)"],
                    "collocations": [
                        "write a prescription: kê đơn thuốc",
                        "fill a prescription: lấy thuốc theo đơn tại quầy dược",
                        "prescription medicine: thuốc kê đơn"
                    ],
                    "exampleEn": "I'll write you a prescription for your stomachache and cough.",
                    "exampleVi": "Tôi sẽ kê cho bạn một đơn thuốc trị đau dạ dày và ho."
                },
                {
                    "id": "vocab-hp0-3",
                    "word": "medical history",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈmedɪkl ˈhɪstəri/",
                    "meaningVi": "tiền sử bệnh lý",
                    "synonyms": ["health background (hồ sơ sức khỏe trước đây)"],
                    "antonyms": [],
                    "collocations": [
                        "check medical history: kiểm tra tiền sử bệnh",
                        "have a history of gastritis: có tiền sử viêm dạ dày",
                        "note down your medical history: ghi chú tiền sử bệnh lý"
                    ],
                    "exampleEn": "Do you have any medical history of stomach problems or anemia?",
                    "exampleVi": "Bạn có tiền sử bệnh lý về dạ dày hay thiếu máu trước đây không?"
                }
            ],
            "sampleDialogue": [],
            "suggestedHints": [
                "I've been having a burning stomachache since yesterday.",
                "I think I'm coming down with the flu and I have a persistent cough.",
                "I often feel dizzy when I stand up, and I have a history of anemia.",
                "Do I need a blood test or any special diet with this medication?"
            ]
        },
        {
            "id": "hospital-reception",
            "order": 1,
            "section": "🏥 Tiếp tân & Đăng ký khám (Reception & Check-in)",
            "titleEn": "Reception, Intake Form & Check-in",
            "titleVi": "Đăng ký khám bệnh, Điền phiếu y tế & Lấy số thứ tự",
            "situation": "Bệnh nhân đến quầy tiếp tân bệnh viện (khám vãng lai không hẹn trước), xuất trình hộ chiếu và thẻ bảo hiểm y tế, điền phiếu khai thông tin y tế (ghi rõ tiền sử đau dạ dày và dị ứng thuốc) và nhận số thứ tự chờ khám.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Receptionist",
                    "titleEn": "Hospital Receptionist",
                    "titleVi": "Nhân viên Lễ tân Bệnh viện",
                    "avatar": "🏥"
                },
                "user": {
                    "id": "user",
                    "name": "Patient",
                    "titleEn": "Patient",
                    "titleVi": "Bệnh nhân (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Good morning! Welcome to City Care Hospital. Do you have an appointment with us today, or are you a walk-in patient?",
            "initialMessageVi": "Chào buổi sáng! Chào mừng bạn đến với Bệnh viện City Care. Hôm nay bạn đã đặt lịch hẹn trước chưa, hay bạn đến khám trực tiếp ạ?",
            "vocabulary": [
                {
                    "id": "vocab-hp1-1",
                    "word": "appointment",
                    "partOfSpeech": "n",
                    "ipa": "/əˈpɔɪntmənt/",
                    "meaningVi": "lịch hẹn khám bệnh",
                    "synonyms": ["booking (đặt lịch)", "scheduled visit (lượt khám đã hẹn)"],
                    "antonyms": ["walk-in (khách/bệnh nhân đến không hẹn trước)"],
                    "collocations": [
                        "make an appointment: đặt lịch hẹn",
                        "have an appointment with Dr. Chen: có lịch hẹn với bác sĩ Chen",
                        "cancel an appointment: hủy lịch hẹn"
                    ],
                    "exampleEn": "I don't have an appointment—I'm here as a walk-in patient.",
                    "exampleVi": "Tôi chưa đặt lịch hẹn—tôi đến khám trực tiếp không hẹn trước ạ."
                },
                {
                    "id": "vocab-hp1-2",
                    "word": "walk-in",
                    "partOfSpeech": "n / adj",
                    "ipa": "/ˈwɔːk ɪn/",
                    "meaningVi": "bệnh nhân đến khám trực tiếp không đặt hẹn trước",
                    "synonyms": ["unscheduled patient (bệnh nhân không hẹn trước)"],
                    "antonyms": ["appointment patient (bệnh nhân có lịch hẹn)"],
                    "collocations": [
                        "walk-in patient: bệnh nhân vãng lai",
                        "accept walk-ins: nhận khám không cần đặt trước",
                        "walk-in clinic: phòng khám tiếp nhận không cần hẹn"
                    ],
                    "exampleEn": "Do you accept walk-in patients this morning?",
                    "exampleVi": "Sáng nay bên mình có nhận bệnh nhân đến khám không hẹn trước không ạ?"
                },
                {
                    "id": "vocab-hp1-3",
                    "word": "insurance card",
                    "partOfSpeech": "n phr",
                    "ipa": "/ɪnˈʃʊrəns kɑːrd/",
                    "meaningVi": "thẻ bảo hiểm y tế",
                    "synonyms": ["health insurance ID (thẻ định danh bảo hiểm sức khỏe)"],
                    "antonyms": ["out-of-pocket (tự chi trả hoàn toàn)"],
                    "collocations": [
                        "present your insurance card: xuất trình thẻ bảo hiểm y tế",
                        "check insurance coverage: kiểm tra phạm vi chi trả bảo hiểm",
                        "valid insurance card: thẻ bảo hiểm còn hiệu lực"
                    ],
                    "exampleEn": "Could I see your passport and your health insurance card, please?",
                    "exampleVi": "Cho tôi xem hộ chiếu và thẻ bảo hiểm y tế của bạn được không ạ?"
                },
                {
                    "id": "vocab-hp1-4",
                    "word": "intake form",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈɪnteɪk fɔːrm/",
                    "meaningVi": "phiếu khai thông tin y tế ban đầu",
                    "synonyms": ["registration form (phiếu đăng ký)", "patient questionnaire (bảng hỏi bệnh nhân)"],
                    "antonyms": [],
                    "collocations": [
                        "fill out an intake form: điền phiếu khai thông tin y tế",
                        "complete the medical intake form: hoàn tất phiếu khai y tế"
                    ],
                    "exampleEn": "Please fill out this intake form and list any past stomach issues.",
                    "exampleVi": "Vui lòng điền phiếu khai y tế này và ghi rõ các vấn đề dạ dày trước đây nhé."
                },
                {
                    "id": "vocab-hp1-5",
                    "word": "allergy",
                    "partOfSpeech": "n",
                    "ipa": "/ˈælərdʒi/",
                    "meaningVi": "sự dị ứng (thuốc, thức ăn, thời tiết)",
                    "synonyms": ["sensitivity (sự nhạy cảm/phản ứng)", "adverse reaction (phản ứng bất lợi)"],
                    "antonyms": ["tolerance (sự dung nạp tốt)"],
                    "collocations": [
                        "drug allergy: dị ứng thuốc",
                        "have an allergy to penicillin: bị dị ứng với thuốc penicillin",
                        "allergy section: mục khai báo dị ứng"
                    ],
                    "exampleEn": "I have a mild allergy to penicillin, so I'll note that on the form.",
                    "exampleVi": "Tôi bị dị ứng nhẹ với penicillin nên tôi sẽ ghi rõ vào phiếu."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Receptionist",
                    "textEn": "Good morning! Welcome to City Care Hospital. Do you have an appointment with us today, or are you a walk-in patient?",
                    "textVi": "Chào buổi sáng! Chào mừng bạn đến với Bệnh viện City Care. Hôm nay bạn đã đặt lịch hẹn trước chưa, hay bạn đến khám trực tiếp ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Hi there! I'm a walk-in. I've had a really bad stomachache and felt dizzy since early morning, so I'd love to see a general doctor.",
                    "textVi": "Chào bạn! Tôi đến khám không hẹn trước. Tôi bị đau dạ dày dữ dội và hơi chóng mặt từ sáng sớm nên muốn gặp bác sĩ đa khoa ạ."
                },
                {
                    "speaker": "ai",
                    "roleName": "Receptionist",
                    "textEn": "Oh, I'm sorry to hear that! We can definitely fit you in. May I see your passport and insurance card, please? Also, here's a quick intake form for you.",
                    "textVi": "Ôi, rất tiếc khi nghe vậy ạ! Bên tôi chắc chắn xếp lịch khám cho bạn được. Cho tôi xem hộ chiếu và thẻ bảo hiểm y tế nhé? Ngoài ra, mời bạn điền nhanh phiếu khai y tế này ạ."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Sure thing, here are my passport and card. Should I mention my past stomachache history and penicillin allergy on the form?",
                    "textVi": "Dạ đây, hộ chiếu và thẻ bảo hiểm của tôi đây ạ. Tôi có cần ghi tiền sử đau dạ dày trước đây và dị ứng penicillin vào phiếu không?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Receptionist",
                    "textEn": "Yes, please! Put both under the medical history and drug allergies sections so the doctor knows right away. Just take a seat while I verify your insurance.",
                    "textVi": "Có ạ! Bạn ghi cả hai vào mục tiền sử bệnh và dị ứng thuốc để bác sĩ nắm ngay nhé. Bạn cứ ngồi nghỉ một lát trong khi tôi kiểm tra bảo hiểm."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "All filled out! Roughly how long is the wait right now?",
                    "textVi": "Tôi điền xong hết rồi đây! Hiện tại thì chờ khoảng bao lâu nữa vậy bạn?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Receptionist",
                    "textEn": "Your insurance is all set. Here's your queue number, B-14. It'll be about 15 minutes—please head to Waiting Area 2 on the second floor, and the nurse will call you.",
                    "textVi": "Bảo hiểm của bạn xong xuôi rồi ạ. Đây là số thứ tự của bạn, B-14. Sẽ mất khoảng 15 phút—bạn lên Khu vực Chờ số 2 ở tầng 2 nhé, lát nữa y tá sẽ gọi tên bạn."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Got it, thank you so much!",
                    "textVi": "Tôi hiểu rồi, cảm ơn bạn nhiều nhé!"
                }
            ],
            "suggestedHints": [
                "Hi, I'm a walk-in patient. Can I see a general doctor today?",
                "Here are my passport and insurance card.",
                "Should I note my stomachache history and penicillin allergy on the intake form?",
                "All filled out! How long is the wait right now?"
            ]
        },
        {
            "id": "hospital-consultation",
            "order": 2,
            "section": "🩺 Phòng khám & Mô tả triệu chứng (Doctor Consultation)",
            "titleEn": "Doctor Consultation & Describing Symptoms",
            "titleVi": "Khám với Bác sĩ & Mô tả triệu chứng (Dạ dày, Cúm, Ho, Thiếu máu)",
            "situation": "Bệnh nhân vào phòng khám gặp Bác sĩ Sarah Chen để mô tả chi tiết các triệu chứng đang gặp phải: đau rát dạ dày (viêm dạ dày), dấu hiệu cảm cúm kèm ho dai dẳng, và cảm giác hoa mắt chóng mặt do tiền sử thiếu máu; sau đó bác sĩ chỉ định xét nghiệm máu và kê đơn thuốc.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Dr. Sarah Chen",
                    "titleEn": "Doctor (Dr. Sarah Chen)",
                    "titleVi": "Bác sĩ Sarah Chen",
                    "avatar": "🩺"
                },
                "user": {
                    "id": "user",
                    "name": "Patient",
                    "titleEn": "Patient",
                    "titleVi": "Bệnh nhân (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Come on in! I'm Dr. Sarah Chen. I see on your intake form that you're having a stomachache and some dizziness. When did all this start?",
            "initialMessageVi": "Mời bạn vào! Tôi là Bác sĩ Sarah Chen. Tôi thấy trên phiếu khai bạn đang bị đau dạ dày và hơi chóng mặt. Các triệu chứng này bắt đầu từ khi nào vậy?",
            "vocabulary": [
                {
                    "id": "vocab-hp2-1",
                    "word": "stomachache",
                    "partOfSpeech": "n",
                    "ipa": "/ˈstʌmək eɪk/",
                    "meaningVi": "đau dạ dày, đau bụng",
                    "synonyms": ["stomach pain (cơn đau dạ dày)", "abdominal pain (đau vùng bụng)"],
                    "antonyms": [],
                    "collocations": [
                        "burning stomachache: cơn đau rát dạ dày",
                        "have a bad stomachache: bị đau dạ dày nặng",
                        "stomachache after meals: đau bụng sau khi ăn"
                    ],
                    "exampleEn": "I've had a burning stomachache for three days, especially when I skip meals.",
                    "exampleVi": "Tôi bị đau rát dạ dày 3 ngày nay rồi, nhất là những lúc bỏ bữa."
                },
                {
                    "id": "vocab-hp2-2",
                    "word": "gastritis",
                    "partOfSpeech": "n",
                    "ipa": "/ɡæˈstraɪtɪs/",
                    "meaningVi": "bệnh viêm dạ dày",
                    "synonyms": ["stomach inflammation (viêm niêm mạc dạ dày)"],
                    "antonyms": [],
                    "collocations": [
                        "mild gastritis: viêm dạ dày nhẹ",
                        "flare-up of gastritis: đợt tái phát viêm dạ dày",
                        "treat gastritis: điều trị viêm dạ dày"
                    ],
                    "exampleEn": "That burning feeling sounds like a flare-up of mild gastritis.",
                    "exampleVi": "Cảm giác đau rát đó nghe giống một đợt tái phát viêm dạ dày nhẹ."
                },
                {
                    "id": "vocab-hp2-3",
                    "word": "persistent cough",
                    "partOfSpeech": "n phr",
                    "ipa": "/pərˈsɪstənt kɔːf/",
                    "meaningVi": "cơn ho dai dẳng, ho kéo dài",
                    "synonyms": ["lingering cough (ho kéo dài)", "chronic cough (ho mạn tính)"],
                    "antonyms": ["mild cough (ho nhẹ thoáng qua)"],
                    "collocations": [
                        "develop a persistent cough: bị ho kéo dài",
                        "persistent dry cough: ho khan dai dẳng",
                        "soothe a persistent cough: làm dịu cơn ho kéo dài"
                    ],
                    "exampleEn": "On top of the flu, I've had a persistent dry cough that keeps me up at night.",
                    "exampleVi": "Ngoài cảm cúm ra, tôi còn bị ho khan dai dẳng khiến ban đêm không ngủ được."
                },
                {
                    "id": "vocab-hp2-4",
                    "word": "anemia",
                    "partOfSpeech": "n",
                    "ipa": "/əˈniːmiə/",
                    "meaningVi": "bệnh thiếu máu",
                    "synonyms": ["iron deficiency (thiếu sắt)", "low red blood cell count (giảm hồng cầu)"],
                    "antonyms": [],
                    "collocations": [
                        "mild anemia: thiếu máu nhẹ",
                        "screen for anemia: xét nghiệm tầm soát thiếu máu",
                        "iron-deficiency anemia: thiếu máu do thiếu sắt"
                    ],
                    "exampleEn": "Let's run a quick blood test to check if your anemia is back.",
                    "exampleVi": "Để tôi cho làm xét nghiệm máu nhanh xem tình trạng thiếu máu của bạn có quay lại không nhé."
                },
                {
                    "id": "vocab-hp2-5",
                    "word": "dizziness",
                    "partOfSpeech": "n",
                    "ipa": "/ˈdɪzinəs/",
                    "meaningVi": "chứng chóng mặt, hoa mắt",
                    "synonyms": ["lightheadedness (cảm giác choáng váng)", "vertigo (chóng mặt quay cuồng)"],
                    "antonyms": ["steadiness (sự vững vàng)"],
                    "collocations": [
                        "experience dizziness: gặp tình trạng chóng mặt",
                        "sudden dizziness: cơn chóng mặt đột ngột",
                        "dizziness when standing up: chóng mặt khi đứng dậy"
                    ],
                    "exampleEn": "The dizziness hits me whenever I stand up too fast.",
                    "exampleVi": "Cơn chóng mặt ập đến mỗi khi tôi đứng dậy quá nhanh."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Dr. Sarah Chen",
                    "textEn": "Come on in! I'm Dr. Sarah Chen. I see on your intake form that you're having a stomachache and some dizziness. When did all this start?",
                    "textVi": "Mời bạn vào! Tôi là Bác sĩ Sarah Chen. Tôi thấy trên phiếu khai bạn đang bị đau dạ dày và hơi chóng mặt. Các triệu chứng này bắt đầu từ khi nào vậy?"
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "It started about three days ago. My stomach feels like it's burning whenever I skip a meal. Plus, I feel like I'm coming down with the flu and I've got this persistent dry cough.",
                    "textVi": "Khoảng ba ngày trước ạ. Dạ dày tôi cứ đau rát mỗi khi lỡ bữa. Thêm nữa, tôi thấy người như sắp cảm cúm và bị ho khan dai dẳng nữa."
                },
                {
                    "speaker": "ai",
                    "roleName": "Dr. Sarah Chen",
                    "textEn": "Let me check your temperature and listen to your lungs first... Okay, you have a slight fever, and your throat is a bit red. What about the dizziness—do you also feel unusually tired?",
                    "textVi": "Để tôi đo nhiệt độ và nghe phổi cho bạn trước nhé... Rồi, bạn có sốt nhẹ và họng hơi đỏ. Còn tình trạng chóng mặt thì sao—bạn có thấy mệt mỏi bất thường không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Yes, totally drained! Whenever I stand up quickly, everything spins a bit. I had mild anemia last year, so I'm wondering if that's acting up again.",
                    "textVi": "Có ạ, người mệt rã rời luôn! Mỗi lần đứng dậy nhanh là mọi thứ hơi quay cuồng. Năm ngoái tôi từng bị thiếu máu nhẹ nên không biết có phải nó tái phát không."
                },
                {
                    "speaker": "ai",
                    "roleName": "Dr. Sarah Chen",
                    "textEn": "Good catch mentioning that. It looks like a combination of mild gastritis, a viral flu with a cough, and possibly low iron. I'd like to order a quick blood test to check your anemia levels.",
                    "textVi": "Bạn nhắc chi tiết đó rất chuẩn đấy. Có vẻ bạn đang bị kết hợp giữa viêm dạ dày nhẹ, cảm cúm siêu vi kèm ho, và có khả năng thiếu sắt. Tôi muốn chỉ định xét nghiệm máu nhanh để kiểm tra mức độ thiếu máu."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Sounds good. Do I need to fast for the blood test, or can I do it right now?",
                    "textVi": "Dạ vâng. Xét nghiệm máu này tôi có cần nhịn ăn không, hay làm ngay bây giờ được luôn ạ?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Dr. Sarah Chen",
                    "textEn": "No fasting needed, and results take about 20 minutes. Meanwhile, I'm prescribing stomach-coating medicine, flu relief, cough syrup, and iron supplements.",
                    "textVi": "Không cần nhịn ăn đâu, kết quả có sau khoảng 20 phút nhé. Trong lúc đó, tôi sẽ kê thuốc bảo vệ niêm mạc dạ dày, thuốc giảm triệu chứng cúm, si-rô ho và viên bổ sung sắt."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Awesome, thank you! Just to double-check, none of these have penicillin, right?",
                    "textVi": "Tuyệt quá, cảm ơn bác sĩ! Cho tôi hỏi lại cho chắc là mấy thuốc này không có penicillin đúng không ạ?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Dr. Sarah Chen",
                    "textEn": "Don't worry, I checked your allergy note—everything is completely penicillin-free. Head to the lab down the hall first, then pick up your meds at the pharmacy.",
                    "textVi": "Đừng lo, tôi đã kiểm tra ghi chú dị ứng của bạn rồi—tất cả đều hoàn toàn không chứa penicillin. Bạn ra phòng xét nghiệm cuối hành lang trước, rồi ghé quầy thuốc lấy đơn nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Got it. Thanks so much for your help, Dr. Chen!",
                    "textVi": "Tôi rõ rồi. Cảm ơn Bác sĩ Chen nhiều lắm ạ!"
                }
            ],
            "suggestedHints": [
                "I've had a burning stomachache for three days and a persistent dry cough.",
                "I feel dizzy when I stand up, and I had mild anemia last year.",
                "Do I need to fast for the blood test?",
                "Just to double-check, none of these medications contain penicillin, right?"
            ]
        },
        {
            "id": "hospital-pharmacy-billing",
            "order": 3,
            "section": "💊 Quầy thuốc & Thanh toán (Pharmacy & Billing)",
            "titleEn": "Pharmacy Dosage, Insurance & Medical Receipt",
            "titleVi": "Nhận thuốc theo đơn, Hướng dẫn liều dùng & Hóa đơn bảo hiểm",
            "situation": "Bệnh nhân đến quầy thuốc bệnh viện để nhận đơn thuốc gồm thuốc dạ dày, thuốc cúm, si-rô ho và viên bổ sung sắt trị thiếu máu; hỏi kỹ liều dùng trước/sau bữa ăn, sau đó thanh toán phần đồng chi trả và xin hóa đơn y tế chi tiết để làm hồ sơ bảo hiểm.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Pharmacist",
                    "titleEn": "Hospital Pharmacist",
                    "titleVi": "Dược sĩ Bệnh viện",
                    "avatar": "💊"
                },
                "user": {
                    "id": "user",
                    "name": "Patient",
                    "titleEn": "Patient",
                    "titleVi": "Bệnh nhân (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hello! I have Dr. Chen's prescription and your lab slip ready. Are you ready to go over your medications and settle the bill?",
            "initialMessageVi": "Chào bạn! Tôi đã chuẩn bị xong đơn thuốc của Bác sĩ Chen và phiếu xét nghiệm rồi ạ. Bạn sẵn sàng nghe hướng dẫn dùng thuốc và thanh toán chưa?",
            "vocabulary": [
                {
                    "id": "vocab-hp3-1",
                    "word": "dosage",
                    "partOfSpeech": "n",
                    "ipa": "/ˈdəʊsɪdʒ/",
                    "meaningVi": "liều lượng (thuốc)",
                    "synonyms": ["dose (liều dùng)", "recommended amount (lượng khuyến cáo)"],
                    "antonyms": ["overdose (quá liều)"],
                    "collocations": [
                        "check the dosage: kiểm tra liều dùng",
                        "recommended dosage: liều lượng khuyến cáo",
                        "follow the dosage instructions: tuân thủ hướng dẫn liều dùng"
                    ],
                    "exampleEn": "Could you double-check the dosage for the flu medicine and cough syrup?",
                    "exampleVi": "Bạn kiểm tra lại giúp tôi liều lượng của thuốc cúm và si-rô ho được không?"
                },
                {
                    "id": "vocab-hp3-2",
                    "word": "iron supplement",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈaɪərn ˈsʌplɪmənt/",
                    "meaningVi": "viên uống bổ sung sắt (trị thiếu máu)",
                    "synonyms": ["iron tablet (viên sắt)", "iron pill (thuốc sắt)"],
                    "antonyms": [],
                    "collocations": [
                        "take an iron supplement: uống bổ sung sắt",
                        "iron supplement for anemia: thuốc sắt trị thiếu máu",
                        "absorb iron better: hấp thụ sắt tốt hơn"
                    ],
                    "exampleEn": "Take one iron supplement daily with vitamin C, and avoid tea or coffee.",
                    "exampleVi": "Mỗi ngày uống một viên sắt cùng vitamin C, và tránh uống chung với trà hoặc cà phê nhé."
                },
                {
                    "id": "vocab-hp3-3",
                    "word": "cough syrup",
                    "partOfSpeech": "n phr",
                    "ipa": "/kɔːf ˈsɪrəp/",
                    "meaningVi": "si-rô trị ho",
                    "synonyms": ["cough medicine (thuốc ho dạng lỏng)"],
                    "antonyms": [],
                    "collocations": [
                        "a spoonful of cough syrup: một thìa si-rô ho",
                        "herbal cough syrup: si-rô ho thảo dược",
                        "non-drowsy cough syrup: si-rô ho không gây buồn ngủ"
                    ],
                    "exampleEn": "Take 10 ml of this cough syrup three times a day, especially before bed.",
                    "exampleVi": "Uống 10 ml si-rô ho này 3 lần một ngày, đặc biệt là trước khi đi ngủ."
                },
                {
                    "id": "vocab-hp3-4",
                    "word": "empty stomach",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈempti ˈstʌmək/",
                    "meaningVi": "lúc bụng đói (trước khi ăn)",
                    "synonyms": ["before meals (trước bữa ăn)"],
                    "antonyms": ["full stomach (lúc no)", "after meals (sau bữa ăn)"],
                    "collocations": [
                        "take on an empty stomach: uống lúc bụng đói",
                        "30 minutes before meals: trước bữa ăn 30 phút"
                    ],
                    "exampleEn": "Take the stomach medicine on an empty stomach, 30 minutes before breakfast.",
                    "exampleVi": "Hãy uống thuốc dạ dày lúc bụng đói, trước bữa sáng 30 phút nhé."
                },
                {
                    "id": "vocab-hp3-5",
                    "word": "medical receipt",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈmedɪkl rɪˈsiːt/",
                    "meaningVi": "hóa đơn khám chữa bệnh",
                    "synonyms": ["itemized bill (hóa đơn kê chi tiết)", "official invoice (hóa đơn chính thức)"],
                    "antonyms": [],
                    "collocations": [
                        "request a medical receipt: xin hóa đơn y tế",
                        "itemized medical receipt: hóa đơn y tế kê chi tiết từng mục",
                        "submit a receipt for insurance claim: nộp hóa đơn để yêu cầu bồi hoàn bảo hiểm"
                    ],
                    "exampleEn": "Could I get an itemized medical receipt for my insurance claim?",
                    "exampleVi": "Cho tôi xin hóa đơn y tế chi tiết để nộp làm thủ tục bảo hiểm được không?"
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Pharmacist",
                    "textEn": "Hello! I have Dr. Chen's prescription and your lab slip ready. Are you ready to go over your medications and settle the bill?",
                    "textVi": "Chào bạn! Tôi đã chuẩn bị xong đơn thuốc của Bác sĩ Chen và phiếu xét nghiệm rồi ạ. Bạn sẵn sàng nghe hướng dẫn dùng thuốc và thanh toán chưa?"
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Yes, please! Could you walk me through the dosage and when to take each one? Especially the stomach medicine and the iron supplement.",
                    "textVi": "Dạ vâng! Bạn hướng dẫn giúp mình liều lượng và thời điểm uống từng loại nhé? Nhất là thuốc dạ dày và viên bổ sung sắt ạ."
                },
                {
                    "speaker": "ai",
                    "roleName": "Pharmacist",
                    "textEn": "Of course. First, take the stomach medicine on an empty stomach—about 30 minutes before breakfast and dinner. Then take the flu tablets right after meals so they don't irritate your stomach.",
                    "textVi": "Chắc chắn rồi ạ. Đầu tiên, thuốc dạ dày bạn uống lúc bụng đói—khoảng 30 phút trước bữa sáng và bữa tối. Còn thuốc cảm cúm thì uống ngay sau khi ăn để tránh kích ứng dạ dày nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Got it—stomach pills before meals, flu pills after. What about the cough syrup and the iron supplement for my anemia?",
                    "textVi": "Mình nhớ rồi—thuốc dạ dày trước ăn, thuốc cúm sau ăn. Thế còn si-rô ho và viên sắt trị thiếu máu thì sao ạ?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Pharmacist",
                    "textEn": "For the cough syrup, take 10 ml three times a day, and once right before bed. For the iron supplement, take one tablet daily with a glass of orange juice—avoid tea or coffee for two hours.",
                    "textVi": "Với si-rô ho, bạn uống 10 ml ngày 3 lần, và một lần ngay trước khi ngủ. Còn viên sắt thì uống ngày 1 viên cùng nước cam—tránh uống trà hay cà phê trong vòng 2 tiếng nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "Super clear, thanks! How much is my total after insurance?",
                    "textVi": "Rõ ràng quá, cảm ơn bạn! Tổng chi phí sau khi trừ bảo hiểm của mình là bao nhiêu vậy?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Pharmacist",
                    "textEn": "Your insurance covered 80%, so your co-pay for the consultation, blood test, and meds comes to $28. Would you like to pay by card or cash?",
                    "textVi": "Bảo hiểm đã chi trả 80%, nên phần đồng chi trả cho tiền khám, xét nghiệm máu và thuốc là $28 ạ. Bạn muốn thanh toán bằng thẻ hay tiền mặt?"
                },
                {
                    "speaker": "user",
                    "roleName": "Patient",
                    "textEn": "By card, please. Oh, and could I get an itemized medical receipt for my insurance claim?",
                    "textVi": "Mình trả bằng thẻ nhé. À, cho mình xin hóa đơn y tế chi tiết để nộp hồ sơ bảo hiểm luôn được không?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Pharmacist",
                    "textEn": "Here's your itemized medical receipt and your bag of medications—I've written the schedule on every label. Feel better soon!",
                    "textVi": "Đây là hóa đơn y tế chi tiết và túi thuốc của bạn—tôi đã ghi rõ lịch uống lên từng nhãn rồi ạ. Chúc bạn mau khỏe nhé!"
                }
            ],
            "suggestedHints": [
                "Could you explain the dosage and whether to take these before or after meals?",
                "How should I take the iron supplement and cough syrup?",
                "How much is the total after insurance?",
                "Can I pay by card and get an itemized medical receipt for my insurance claim?"
            ]
        }
    ],
    "appendix": """## 📋 PHỤ LỤC: TỔNG HỢP MẪU CÂU GIAO TIẾP BỆNH VIỆN (HOSPITAL PHRASEBOOK)

### 1. Tại Quầy Tiếp Tân (Reception & Check-in)
1. **I'm a walk-in patient. Can I see a general doctor today?**
   - Tôi đến khám trực tiếp không hẹn trước. Hôm nay tôi có thể gặp bác sĩ đa khoa không?
2. **I have an appointment with Dr. Sarah Chen at 9:30 AM.**
   - Tôi có lịch hẹn với Bác sĩ Sarah Chen lúc 9:30 sáng.
3. **Here are my passport and health insurance card.**
   - Đây là hộ chiếu và thẻ bảo hiểm y tế của tôi ạ.
4. **I have a history of gastritis and a penicillin allergy.**
   - Tôi có tiền sử viêm dạ dày và bị dị ứng với penicillin.
5. **What is my queue number, and how long is the wait?**
   - Số thứ tự của tôi là bao nhiêu, và phải chờ khoảng bao lâu ạ?

### 2. Mô Tả Triệu Chứng Với Bác Sĩ (Describing Symptoms)
6. **I've had a burning stomachache for three days.**
   - Tôi bị đau rát dạ dày ba ngày nay rồi ạ.
7. **I feel like I'm coming down with the flu and have a slight fever.**
   - Tôi cảm thấy như sắp bị cảm cúm và có hơi sốt nhẹ.
8. **I have a persistent dry cough that keeps me awake at night.**
   - Tôi bị ho khan dai dẳng khiến ban đêm không ngủ được.
9. **I often feel dizzy when I stand up, and I have mild anemia.**
   - Tôi hay bị chóng mặt khi đứng dậy, và tôi có tiền sử thiếu máu nhẹ.
10. **Do I need to fast for the blood test?**
    - Làm xét nghiệm máu này tôi có cần nhịn ăn không ạ?

### 3. Tại Quầy Thuốc & Thanh Toán Bảo Hiểm (Pharmacy & Billing)
11. **Should I take this medicine on an empty stomach or after meals?**
    - Thuốc này tôi nên uống lúc bụng đói hay sau bữa ăn ạ?
12. **What is the recommended dosage for the cough syrup?**
    - Liều lượng khuyến cáo cho si-rô ho là bao nhiêu ạ?
13. **Should I avoid anything while taking the iron supplement?**
    - Khi uống viên bổ sung sắt tôi có cần kiêng gì không ạ?
14. **How much is my co-pay after insurance?**
    - Phần đồng chi trả sau khi trừ bảo hiểm là bao nhiêu ạ?
15. **Could I get an itemized medical receipt for my insurance claim?**
    - Cho tôi xin hóa đơn y tế chi tiết để làm thủ tục bảo hiểm được không ạ?
"""
}
