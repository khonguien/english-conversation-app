# -*- coding: utf-8 -*-
"""Shopping topic definition (Tech, Cosmetics & Groceries)."""

SHOPPING_DATA = {
    "id": "shopping",
    "titleEn": "Smart Shopping (Tech, Beauty & Groceries)",
    "titleVi": "Mua Sắm Thông Minh (Công nghệ, Mỹ phẩm & Thực phẩm)",
    "icon": "🛍️",
    "description": "Luyện giao tiếp mua sắm thực tế: hỏi thông số & bảo hành đồ công nghệ, tư vấn mỹ phẩm theo loại da, và đi siêu thị chọn thực phẩm & tự thanh toán.",
    "scenarios": [
        {
            "id": "shopping-freetalk",
            "order": 0,
            "section": "🌟 THỰC CHIẾN TỰ DO (OPEN ROLEPLAY)",
            "titleEn": "Shopping Free Talk (Không Giới Hạn)",
            "titleVi": "Thực chiến mua sắm tự do",
            "situation": "Phòng thực chiến tự do: AI đóng vai Chuyên viên tư vấn mua sắm tại trung tâm thương mại quốc tế (Shopping Concierge). Bạn có thể hỏi đường đến gian hàng công nghệ, mỹ phẩm, siêu thị, hỏi hàng miễn thuế (duty-free), hoặc chính sách đổi trả!",
            "isFreeTalk": True,
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Shopping Concierge",
                    "titleEn": "Shopping Concierge",
                    "titleVi": "Chuyên viên Tư vấn Mua sắm",
                    "avatar": "🛍️"
                },
                "user": {
                    "id": "user",
                    "name": "Shopper",
                    "titleEn": "Shopper",
                    "titleVi": "Khách mua sắm (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hi there! Welcome to Horizon Mall. Are you looking for a specific store today, or just browsing around?",
            "initialMessageVi": "Chào bạn! Chào mừng bạn đến Horizon Mall. Hôm nay bạn đang tìm cửa hàng cụ thể nào hay chỉ đi dạo xem đồ thôi ạ?",
            "vocabulary": [
                {
                    "id": "vocab-s0-1",
                    "word": "just browsing",
                    "partOfSpeech": "phr",
                    "ipa": "/dʒʌst ˈbraʊzɪŋ/",
                    "meaningVi": "chỉ đang xem qua thôi (chưa định mua ngay)",
                    "synonyms": ["just looking around (chỉ đi xem xung quanh)"],
                    "antonyms": ["looking for something specific (tìm món đồ cụ thể)"],
                    "collocations": [
                        "I'm just browsing, thanks: Tôi chỉ xem qua thôi, cảm ơn",
                        "feel free to browse: cứ tự nhiên xem nhé"
                    ],
                    "exampleEn": "No rush at all, I'm just browsing for now. I'll let you know if I need help!",
                    "exampleVi": "Không vội đâu, hiện tại tôi chỉ xem qua thôi. Có gì cần giúp tôi sẽ gọi bạn nhé!"
                },
                {
                    "id": "vocab-s0-2",
                    "word": "duty-free",
                    "partOfSpeech": "adj",
                    "ipa": "/ˌduːti ˈfriː/",
                    "meaningVi": "miễn thuế (dành cho khách quốc tế)",
                    "synonyms": ["tax-free (không tính thuế)"],
                    "antonyms": ["taxable (chịu thuế)"],
                    "collocations": [
                        "duty-free shop: cửa hàng miễn thuế",
                        "eligible for duty-free shopping: đủ điều kiện mua hàng miễn thuế"
                    ],
                    "exampleEn": "Do you have a duty-free counter for international travelers?",
                    "exampleVi": "Ở đây có quầy miễn thuế dành cho khách du lịch quốc tế không?"
                },
                {
                    "id": "vocab-s0-3",
                    "word": "exchange policy",
                    "partOfSpeech": "n phr",
                    "ipa": "/ɪksˈtʃeɪndʒ ˈpɑːləsi/",
                    "meaningVi": "chính sách đổi hàng (sang mẫu/màu/size khác)",
                    "synonyms": ["swap policy (chính sách đổi ngang)"],
                    "antonyms": ["final sale (hàng miễn đổi trả)"],
                    "collocations": [
                        "check the exchange policy: kiểm tra chính sách đổi hàng",
                        "keep the receipt for an exchange: giữ hóa đơn để đổi hàng"
                    ],
                    "exampleEn": "What's your exchange policy if this turns out to be the wrong gift?",
                    "exampleVi": "Chính sách đổi hàng bên mình thế nào nếu món quà này không hợp ạ?"
                }
            ],
            "sampleDialogue": [],
            "suggestedHints": [
                "I'm just browsing for now, thanks!",
                "Which floor is the electronics or cosmetics section on?",
                "Is this store eligible for duty-free or tax refund?",
                "What's your exchange policy on sale items?"
            ]
        },
        {
            "id": "shopping-tech",
            "order": 1,
            "section": "🎧 Cửa hàng Công nghệ (Tech & Electronics Store)",
            "titleEn": "Buying Tech, Specs & International Warranty",
            "titleVi": "Mua đồ Công nghệ, Thông số & Bảo hành",
            "situation": "Bạn ghé cửa hàng công nghệ khi đi du lịch/công tác để mua tai nghe chống ồn và sạc dự phòng. Bạn hỏi thông số kỹ thuật, độ tương thích, máy trưng bày, thu cũ đổi mới, bảo hành quốc tế, chính sách đổi trả và hoàn thuế.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Tech Specialist",
                    "titleEn": "Tech Specialist",
                    "titleVi": "Chuyên viên Công nghệ",
                    "avatar": "🎧"
                },
                "user": {
                    "id": "user",
                    "name": "Customer",
                    "titleEn": "Customer",
                    "titleVi": "Khách mua hàng (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hey there! Welcome to Nova Tech. Looking for headphones, chargers, or something else today?",
            "initialMessageVi": "Chào bạn! Chào mừng đến Nova Tech. Hôm nay bạn đang tìm tai nghe, sạc hay thiết bị nào khác ạ?",
            "vocabulary": [
                {
                    "id": "vocab-s1-1",
                    "word": "specs",
                    "partOfSpeech": "n",
                    "ipa": "/speks/",
                    "meaningVi": "thông số kỹ thuật (viết tắt của specifications)",
                    "synonyms": ["specifications (thông số chi tiết)", "technical details (chi tiết kỹ thuật)"],
                    "antonyms": [],
                    "collocations": [
                        "check the specs: kiểm tra thông số kỹ thuật",
                        "high-end specs: cấu hình/thông số cao cấp"
                    ],
                    "exampleEn": "Can you walk me through the battery specs on these earbuds?",
                    "exampleVi": "Bạn nói qua giúp tôi thông số pin của cặp tai nghe này được không?"
                },
                {
                    "id": "vocab-s1-2",
                    "word": "compatible with",
                    "partOfSpeech": "adj phr",
                    "ipa": "/kəmˈpætəbl wɪð/",
                    "meaningVi": "tương thích với (thiết bị, hệ điều hành, cổng sạc)",
                    "synonyms": ["works with (dùng được với)", "supported on (được hỗ trợ trên)"],
                    "antonyms": ["incompatible with (không tương thích với)"],
                    "collocations": [
                        "compatible with both iOS and Android: tương thích cả iOS và Android",
                        "USB-C compatible: tương thích cổng USB-C"
                    ],
                    "exampleEn": "Is this fast charger compatible with my laptop as well?",
                    "exampleVi": "Cục sạc nhanh này có tương thích với laptop của tôi luôn không?"
                },
                {
                    "id": "vocab-s1-3",
                    "word": "display model",
                    "partOfSpeech": "n phr",
                    "ipa": "/dɪˈspleɪ ˈmɑːdl/",
                    "meaningVi": "máy trưng bày / hàng mẫu dùng thử tại quầy",
                    "synonyms": ["demo unit (máy demo)", "floor model (hàng trưng bày)"],
                    "antonyms": ["brand-new sealed box (hàng mới nguyên seal)"],
                    "collocations": [
                        "try out the display model: dùng thử máy trưng bày",
                        "discount on a display model: giảm giá cho hàng trưng bày"
                    ],
                    "exampleEn": "Can I test the noise cancellation on the display model first?",
                    "exampleVi": "Tôi thử tính năng chống ồn trên máy trưng bày trước được không?"
                },
                {
                    "id": "vocab-s1-4",
                    "word": "in stock",
                    "partOfSpeech": "adj phr",
                    "ipa": "/ɪn stɑːk/",
                    "meaningVi": "còn hàng trong kho",
                    "synonyms": ["available (có sẵn)", "on hand (đang có sẵn)"],
                    "antonyms": ["out of stock (hết hàng)", "sold out (đã bán hết)"],
                    "collocations": [
                        "check if it's in stock: kiểm tra xem còn hàng không",
                        "back in stock: có hàng trở lại"
                    ],
                    "exampleEn": "Do you have the matte black version in stock right now?",
                    "exampleVi": "Hiện tại bên bạn có sẵn bản màu đen nhám trong kho không?"
                },
                {
                    "id": "vocab-s1-5",
                    "word": "trade-in",
                    "partOfSpeech": "n",
                    "ipa": "/ˈtreɪd ɪn/",
                    "meaningVi": "chương trình thu cũ đổi mới",
                    "synonyms": ["device upgrade credit (trợ giá đổi máy)"],
                    "antonyms": ["full-price purchase (mua mới hoàn toàn)"],
                    "collocations": [
                        "trade-in value: giá trị thu cũ",
                        "do a trade-in: tham gia thu cũ đổi mới"
                    ],
                    "exampleEn": "Do you offer a trade-in if I bring in my old earbuds?",
                    "exampleVi": "Bên mình có hỗ trợ thu cũ đổi mới nếu tôi mang tai nghe cũ qua không?"
                },
                {
                    "id": "vocab-s1-6",
                    "word": "warranty",
                    "partOfSpeech": "n",
                    "ipa": "/ˈwɔːrənti/",
                    "meaningVi": "bảo hành (chính hãng / quốc tế)",
                    "synonyms": ["guarantee (bảo đảm)", "coverage (phạm vi bảo hành)"],
                    "antonyms": ["out of warranty (hết hạn bảo hành)"],
                    "collocations": [
                        "international warranty: bảo hành quốc tế",
                        "covered under a 1-year warranty: được bảo hành 1 năm"
                    ],
                    "exampleEn": "Does this come with an international warranty I can use back home?",
                    "exampleVi": "Sản phẩm này có bảo hành quốc tế để tôi dùng khi về nước không?"
                },
                {
                    "id": "vocab-s1-7",
                    "word": "return policy",
                    "partOfSpeech": "n phr",
                    "ipa": "/rɪˈtɜːrn ˈpɑːləsi/",
                    "meaningVi": "chính sách đổi trả hàng",
                    "synonyms": ["refund policy (chính sách hoàn tiền)"],
                    "antonyms": ["no-return policy (không nhận trả hàng)"],
                    "collocations": [
                        "14-day return policy: chính sách đổi trả trong 14 ngày",
                        "unopened items: sản phẩm chưa bóc hộp"
                    ],
                    "exampleEn": "Just in case, what's your return policy if there's a hardware issue?",
                    "exampleVi": "Phòng trường hợp có lỗi phần cứng, chính sách đổi trả bên mình thế nào ạ?"
                },
                {
                    "id": "vocab-s1-8",
                    "word": "tax refund",
                    "partOfSpeech": "n phr",
                    "ipa": "/tæks ˈriːfʌnd/",
                    "meaningVi": "hoàn thuế (dành cho khách du lịch)",
                    "synonyms": ["VAT refund (hoàn thuế GTGT)"],
                    "antonyms": [],
                    "collocations": [
                        "claim a tax refund: làm thủ tục hoàn thuế",
                        "tax refund form: tờ khai hoàn thuế"
                    ],
                    "exampleEn": "Could you process a tax refund form for me at checkout?",
                    "exampleVi": "Khi thanh toán bạn làm giúp tôi tờ khai hoàn thuế luôn được không?"
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Tech Specialist",
                    "textEn": "Hey there! Welcome to Nova Tech. Looking for headphones, chargers, or something else today?",
                    "textVi": "Chào bạn! Chào mừng đến Nova Tech. Hôm nay bạn đang tìm tai nghe, sạc hay thiết bị nào khác ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Hi! I'm looking for wireless earbuds with good noise cancellation. Can I try the display model first, and also check the battery specs?",
                    "textVi": "Chào bạn! Tôi đang tìm tai nghe không dây chống ồn tốt. Tôi dùng thử máy trưng bày trước và xem qua thông số pin được không?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Tech Specialist",
                    "textEn": "Sure thing! The display model is right here. These get up to 8 hours on a single charge, and the case adds another 24 hours. They're compatible with both iOS and Android.",
                    "textVi": "Được chứ ạ! Máy trưng bày ở ngay đây. Mẫu này pin dùng được 8 tiếng mỗi lần sạc, hộp sạc thêm 24 tiếng nữa. Tai nghe tương thích cả iOS lẫn Android nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Awesome, the sound is super crisp! Do you have the matte black one in stock, and do you happen to do a trade-in for old earbuds?",
                    "textVi": "Tuyệt, âm thanh rất nét! Bên bạn có sẵn bản màu đen nhám trong kho không, và có hỗ trợ thu cũ đổi mới cho tai nghe cũ không?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Tech Specialist",
                    "textEn": "We do have matte black in stock! Unfortunately, we only offer trade-in on phones and laptops, not earbuds. Would you still like a brand-new sealed box?",
                    "textVi": "Bên tôi còn sẵn màu đen nhám ạ! Tiếc là chúng tôi chỉ thu cũ đổi mới cho điện thoại và laptop thôi, chưa áp dụng cho tai nghe. Bạn vẫn muốn lấy hộp mới nguyên seal chứ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Yes, I'll take it. Just before I pay — does it include an international warranty, and what's your return policy if anything goes wrong?",
                    "textVi": "Ừ, tôi lấy chiếc này nhé. Trước khi thanh toán cho tôi hỏi thêm: máy có bảo hành quốc tế không, và chính sách đổi trả thế nào nếu có lỗi ạ?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Tech Specialist",
                    "textEn": "It comes with a 1-year international warranty, and you get a 14-day return policy with your receipt. Are you traveling from abroad?",
                    "textVi": "Máy có bảo hành quốc tế 1 năm và chính sách đổi trả trong 14 ngày nếu giữ hóa đơn ạ. Bạn là khách du lịch nước ngoài đúng không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Yes! Could you process a tax refund form for me as well? I'll pay by Apple Pay.",
                    "textVi": "Đúng rồi! Bạn làm giúp tôi tờ khai hoàn thuế luôn nhé. Tôi thanh toán bằng Apple Pay."
                }
            ],
            "suggestedHints": [
                "Can I test the display model and check the specs?",
                "Is this power bank compatible with a MacBook?",
                "Do you have this in matte black in stock?",
                "Does it come with an international warranty and a tax refund form?"
            ]
        },
        {
            "id": "shopping-cosmetics",
            "order": 2,
            "section": "💄 Cửa hàng Mỹ phẩm (Cosmetics & Duty-Free)",
            "titleEn": "Skincare Consultation, Testers & Shades",
            "titleVi": "Tư vấn Mỹ phẩm, Dùng thử & Chọn tông màu",
            "situation": "Bạn ghé cửa hàng mỹ phẩm (Sephora / Duty-Free) tìm kem dưỡng/kem chống nắng cho da nhạy cảm và son/kem nền. Bạn hỏi sản phẩm không hương liệu, không bít tắc lỗ chân lông, xin dùng thử tester/patch test, chọn tông màu (shade), bản travel-size và kiểm tra hạn sử dụng.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Beauty Advisor",
                    "titleEn": "Beauty Advisor",
                    "titleVi": "Chuyên viên Tư vấn Mỹ phẩm",
                    "avatar": "💄"
                },
                "user": {
                    "id": "user",
                    "name": "Customer",
                    "titleEn": "Customer",
                    "titleVi": "Khách mua hàng (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hello! Welcome to Glow Beauty. Are you looking for skincare or makeup today?",
            "initialMessageVi": "Xin chào! Chào mừng đến Glow Beauty. Hôm nay bạn đang tìm đồ dưỡng da hay trang điểm ạ?",
            "vocabulary": [
                {
                    "id": "vocab-s2-1",
                    "word": "sensitive skin",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈsensətɪv skɪn/",
                    "meaningVi": "da nhạy cảm (dễ kích ứng)",
                    "synonyms": ["reactive skin (da dễ phản ứng)"],
                    "antonyms": ["normal skin (da thường)"],
                    "collocations": [
                        "formulated for sensitive skin: công thức dành cho da nhạy cảm",
                        "combination / oily / dry skin: da hỗn hợp / da dầu / da khô"
                    ],
                    "exampleEn": "I have sensitive, combination skin, so I avoid harsh exfoliants.",
                    "exampleVi": "Tôi thuộc tuýp da hỗn hợp nhạy cảm nên tránh dùng tẩy da chết mạnh."
                },
                {
                    "id": "vocab-s2-2",
                    "word": "fragrance-free",
                    "partOfSpeech": "adj",
                    "ipa": "/ˈfreɪɡrəns friː/",
                    "meaningVi": "không chứa hương liệu",
                    "synonyms": ["unscented (không mùi hương liệu)"],
                    "antonyms": ["scented / perfumed (có hương liệu)"],
                    "collocations": [
                        "fragrance-free moisturizer: kem dưỡng không hương liệu",
                        "alcohol-free and fragrance-free: không cồn và không hương liệu"
                    ],
                    "exampleEn": "Could you recommend a fragrance-free sunscreen that won't sting?",
                    "exampleVi": "Bạn gợi ý giúp tôi loại kem chống nắng không hương liệu để khỏi bị rát da nhé?"
                },
                {
                    "id": "vocab-s2-3",
                    "word": "non-comedogenic",
                    "partOfSpeech": "adj",
                    "ipa": "/ˌnɑːn kəˌmiːdəˈdʒenɪk/",
                    "meaningVi": "không gây bít tắc lỗ chân lông (không gây mụn)",
                    "synonyms": ["won't clog pores (không làm tắc lỗ chân lông)"],
                    "antonyms": ["pore-clogging (gây bít tắc lỗ chân lông)"],
                    "collocations": [
                        "non-comedogenic formula: công thức không gây bít tắc",
                        "safe for acne-prone skin: an toàn cho da dễ lên mụn"
                    ],
                    "exampleEn": "Is this lightweight gel non-comedogenic? I break out easily.",
                    "exampleVi": "Gel dưỡng mỏng nhẹ này có không gây bít tắc lỗ chân lông không? Da tôi dễ lên mụn lắm."
                },
                {
                    "id": "vocab-s2-4",
                    "word": "tester",
                    "partOfSpeech": "n",
                    "ipa": "/ˈtestər/",
                    "meaningVi": "lọ sản phẩm dùng thử tại quầy (kèm sample: gói dùng thử)",
                    "synonyms": ["display sample (mẫu thử tại quầy)"],
                    "antonyms": ["retail product (hàng nguyên hộp để bán)"],
                    "collocations": [
                        "try the tester: thử lọ dùng thử",
                        "free samples at checkout: gói mẫu thử miễn phí khi thanh toán"
                    ],
                    "exampleEn": "Do you have a tester for this serum so I can check the texture?",
                    "exampleVi": "Bạn có lọ dùng thử của serum này để tôi xem chất kem không?"
                },
                {
                    "id": "vocab-s2-5",
                    "word": "patch test",
                    "partOfSpeech": "n",
                    "ipa": "/pætʃ test/",
                    "meaningVi": "thử kích ứng trên một vùng da nhỏ (cổ tay / sau tai)",
                    "synonyms": ["skin sensitivity test (kiểm tra độ kích ứng da)"],
                    "antonyms": [],
                    "collocations": [
                        "do a quick patch test: thử nhanh trên một vùng da nhỏ",
                        "patch test on my wrist: thử lên cổ tay"
                    ],
                    "exampleEn": "I'd like to do a quick patch test on my wrist before deciding.",
                    "exampleVi": "Tôi muốn thử một ít lên cổ tay xem có kích ứng không rồi mới quyết định."
                },
                {
                    "id": "vocab-s2-6",
                    "word": "shade",
                    "partOfSpeech": "n",
                    "ipa": "/ʃeɪd/",
                    "meaningVi": "tông màu (kem nền, phấn, son môi)",
                    "synonyms": ["tone (tông da)", "hue (sắc độ màu)"],
                    "antonyms": [],
                    "collocations": [
                        "find my shade: tìm đúng tông màu hợp da",
                        "warm / cool undertone: tông da ấm / lạnh"
                    ],
                    "exampleEn": "Could you help me match my shade for this tinted moisturizer?",
                    "exampleVi": "Bạn giúp tôi chọn đúng tông màu cho kem dưỡng có màu này được không?"
                },
                {
                    "id": "vocab-s2-7",
                    "word": "travel-size",
                    "partOfSpeech": "adj",
                    "ipa": "/ˈtrævl saɪz/",
                    "meaningVi": "kích cỡ du lịch (nhỏ gọn, mang lên máy bay được)",
                    "synonyms": ["mini size (cỡ nhỏ)", "carry-on friendly (đạt chuẩn hành lý xách tay)"],
                    "antonyms": ["full-size (cỡ tiêu chuẩn lớn)"],
                    "collocations": [
                        "travel-size bottle: chai cỡ du lịch",
                        "under 100ml for carry-on: dưới 100ml để mang xách tay"
                    ],
                    "exampleEn": "Do you carry this cleanser in a travel-size under 100ml?",
                    "exampleVi": "Sữa rửa mặt này bên mình có bản cỡ du lịch dưới 100ml không?"
                },
                {
                    "id": "vocab-s2-8",
                    "word": "expiry date",
                    "partOfSpeech": "n phr",
                    "ipa": "/ɪkˈspaɪəri deɪt/",
                    "meaningVi": "hạn sử dụng (kèm shelf life: thời hạn bảo quản)",
                    "synonyms": ["expiration date (ngày hết hạn)", "shelf life (hạn dùng)"],
                    "antonyms": ["manufacturing date (ngày sản xuất)"],
                    "collocations": [
                        "check the expiry date: kiểm tra hạn sử dụng",
                        "12-month shelf life after opening: dùng trong 12 tháng sau khi mở nắp"
                    ],
                    "exampleEn": "Could you help me check the expiry date on the bottom of the box?",
                    "exampleVi": "Bạn xem giúp tôi hạn sử dụng ở dưới đáy hộp được không?"
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Beauty Advisor",
                    "textEn": "Hello! Welcome to Glow Beauty. Are you looking for skincare or makeup today?",
                    "textVi": "Xin chào! Chào mừng đến Glow Beauty. Hôm nay bạn đang tìm đồ dưỡng da hay trang điểm ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Hi! I'm looking for a daily moisturizer. I have sensitive, combination skin, so I need something fragrance-free and non-comedogenic.",
                    "textVi": "Chào bạn! Tôi đang tìm kem dưỡng ẩm hàng ngày. Tôi thuộc da hỗn hợp nhạy cảm nên cần loại không hương liệu và không gây bít tắc lỗ chân lông."
                },
                {
                    "speaker": "ai",
                    "roleName": "Beauty Advisor",
                    "textEn": "Got it! Our Hydra-Calm Gel is our best pick for that — completely fragrance-free and super lightweight. Here's the tester if you'd like to feel the texture.",
                    "textVi": "Mình hiểu rồi! Gel Hydra-Calm bên mình là lựa chọn tốt nhất — hoàn toàn không hương liệu và rất mỏng nhẹ. Đây là lọ dùng thử nếu bạn muốn kiểm tra chất kem nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Let me do a quick patch test on my wrist. Hmm, feels really soothing! Also, I'm flying carry-on only — do you have it in a travel-size?",
                    "textVi": "Để tôi thử một ít lên cổ tay xem sao. Ừm, dịu nhẹ thật! À, tôi chỉ mang hành lý xách tay — bên bạn có bản kích cỡ du lịch không?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Beauty Advisor",
                    "textEn": "Yes, we have a 50ml travel-size right here! Were you also looking for any makeup, maybe a natural lip tint or foundation?",
                    "textVi": "Có ạ, bên mình có tuýp 50ml cỡ du lịch ngay đây! Bạn có đang tìm thêm đồ trang điểm như son dưỡng có màu hay kem nền tự nhiên không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Actually, yes! Could you help me find my shade in that sheer skin tint? Something natural for warm undertones.",
                    "textVi": "Có đấy! Bạn chọn giúp tôi đúng tông màu cho dòng kem nền mỏng nhẹ kia nhé? Tông tự nhiên cho da undertone ấm ạ."
                },
                {
                    "speaker": "ai",
                    "roleName": "Beauty Advisor",
                    "textEn": "Shade 03 Warm Sand should blend right in! Let's grab a fresh box for you — the expiry date is printed on the bottom, good until 2028.",
                    "textVi": "Tông 03 Warm Sand sẽ tiệp da bạn lắm! Để mình lấy hộp mới cho bạn — hạn sử dụng in dưới đáy hộp, dùng thoải mái đến tận năm 2028 nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Perfect, I'll take both! Do you happen to have any free samples at checkout?",
                    "textVi": "Tuyệt, tôi lấy cả hai nhé! Khi thanh toán bên mình có tặng kèm gói mẫu thử nào không bạn?"
                }
            ],
            "suggestedHints": [
                "I have sensitive skin, so I need something fragrance-free and non-comedogenic.",
                "Can I try the tester and do a patch test on my hand?",
                "Could you help me find my shade?",
                "Do you have a travel-size under 100ml, and what's the expiry date?"
            ]
        },
        {
            "id": "shopping-groceries",
            "order": 3,
            "section": "🛒 Siêu thị Thực phẩm (Supermarket & Groceries)",
            "titleEn": "Grocery Run, Fresh Produce & Self-Checkout",
            "titleVi": "Đi Siêu thị Thực phẩm, Chọn đồ tươi & Tự thanh toán",
            "situation": "Bạn đi siêu thị mua thực phẩm hàng ngày: hỏi lối đi (aisle) đến quầy sữa/trứng hữu cơ, chọn nông sản tươi (produce), kiểm tra hạn sử dụng (best-before date), hỏi cách cân hoa quả, và tự thanh toán ở quầy self-checkout bằng túi vải mang theo.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Store Associate",
                    "titleEn": "Supermarket Staff",
                    "titleVi": "Nhân viên Siêu thị",
                    "avatar": "🛒"
                },
                "user": {
                    "id": "user",
                    "name": "Shopper",
                    "titleEn": "Shopper",
                    "titleVi": "Khách đi siêu thị (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hi! Can I help you find anything in the store today?",
            "initialMessageVi": "Chào bạn! Hôm nay tôi có thể giúp bạn tìm món gì trong siêu thị không ạ?",
            "vocabulary": [
                {
                    "id": "vocab-s3-1",
                    "word": "aisle",
                    "partOfSpeech": "n",
                    "ipa": "/aɪl/",
                    "meaningVi": "dãy hàng / lối đi giữa các kệ siêu thị",
                    "synonyms": ["lane (làn/lối đi)", "section (khu vực hàng)"],
                    "antonyms": [],
                    "collocations": [
                        "in aisle 4: ở dãy hàng số 4",
                        "dairy / snack / beverage aisle: dãy hàng sữa / đồ ăn vặt / đồ uống"
                    ],
                    "exampleEn": "Excuse me, which aisle are the olive oil and pasta sauces in?",
                    "exampleVi": "Xin lỗi, dầu ô-liu và sốt mì Ý nằm ở dãy hàng số mấy vậy ạ?"
                },
                {
                    "id": "vocab-s3-2",
                    "word": "produce",
                    "partOfSpeech": "n",
                    "ipa": "/ˈprɑːduːs/",
                    "meaningVi": "nông sản tươi sống (rau, củ, trái cây)",
                    "synonyms": ["fresh fruits and vegetables (rau củ quả tươi)"],
                    "antonyms": ["packaged / canned food (đồ đóng hộp)"],
                    "collocations": [
                        "fresh produce section: khu vực rau củ quả tươi",
                        "local seasonal produce: nông sản địa phương theo mùa"
                    ],
                    "exampleEn": "The fresh produce section is right at the entrance on your left.",
                    "exampleVi": "Khu nông sản tươi nằm ngay ở lối vào bên tay trái của bạn ạ."
                },
                {
                    "id": "vocab-s3-3",
                    "word": "organic",
                    "partOfSpeech": "adj",
                    "ipa": "/ɔːrˈɡænɪk/",
                    "meaningVi": "hữu cơ (không hóa chất; kèm free-range: chăn thả tự nhiên)",
                    "synonyms": ["certified organic (chứng nhận hữu cơ)", "all-natural (tự nhiên)"],
                    "antonyms": ["conventional / processed (nuôi trồng thông thường / chế biến sẵn)"],
                    "collocations": [
                        "organic vegetables: rau hữu cơ",
                        "free-range eggs: trứng gà thả vườn"
                    ],
                    "exampleEn": "Do you carry organic milk and free-range eggs?",
                    "exampleVi": "Siêu thị mình có bán sữa hữu cơ và trứng gà thả vườn không?"
                },
                {
                    "id": "vocab-s3-4",
                    "word": "best-before date",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˌbest bɪˈfɔːr deɪt/",
                    "meaningVi": "hạn dùng ngon nhất (kèm use-by date: hạn chót an toàn)",
                    "synonyms": ["use-by date (hạn sử dụng cuối)", "sell-by date (hạn bày bán)"],
                    "antonyms": [],
                    "collocations": [
                        "check the best-before date: xem hạn dùng ngon nhất",
                        "past its use-by date: đã quá hạn dùng"
                    ],
                    "exampleEn": "I always grab the yogurt from the back for a later best-before date.",
                    "exampleVi": "Tôi hay lấy hộp sữa chua ở phía sau để có hạn dùng ngon nhất xa hơn."
                },
                {
                    "id": "vocab-s3-5",
                    "word": "weigh",
                    "partOfSpeech": "v",
                    "ipa": "/weɪ/",
                    "meaningVi": "cân trọng lượng (kèm per kilo / by the pound)",
                    "synonyms": ["put on the scale (đặt lên cân)"],
                    "antonyms": [],
                    "collocations": [
                        "weigh the fruit at the scale: cân hoa quả tại bàn cân",
                        "priced per kilo: tính giá theo kilôgam"
                    ],
                    "exampleEn": "Do I need to weigh these apples here, or at the checkout?",
                    "exampleVi": "Tôi cần cân chỗ táo này ở đây luôn hay ra quầy thanh toán mới cân ạ?"
                },
                {
                    "id": "vocab-s3-6",
                    "word": "self-checkout",
                    "partOfSpeech": "n",
                    "ipa": "/ˌself ˈtʃekaʊt/",
                    "meaningVi": "quầy tự thanh toán (khách tự quét mã và trả tiền)",
                    "synonyms": ["automated checkout (quầy thanh toán tự động)"],
                    "antonyms": ["manned register / cashier lane (quầy có thu ngân)"],
                    "collocations": [
                        "use the self-checkout: dùng quầy tự thanh toán",
                        "scan the barcode: quét mã vạch"
                    ],
                    "exampleEn": "If you only have a few items, the self-checkout line moves much faster.",
                    "exampleVi": "Nếu bạn chỉ mua vài món thì qua quầy tự thanh toán sẽ nhanh hơn nhiều đấy."
                },
                {
                    "id": "vocab-s3-7",
                    "word": "reusable bag",
                    "partOfSpeech": "n phr",
                    "ipa": "/riːˈjuːzəbl bæɡ/",
                    "meaningVi": "túi vải / túi tái sử dụng mang theo khi đi mua sắm",
                    "synonyms": ["tote bag (túi vải tote)", "eco-friendly bag (túi thân thiện môi trường)"],
                    "antonyms": ["single-use plastic bag (túi nilông dùng một lần)"],
                    "collocations": [
                        "bring your own reusable bag: tự mang túi tái sử dụng",
                        "place your bag in the bagging area: đặt túi của bạn lên khu vực đóng gói"
                    ],
                    "exampleEn": "No bag needed, thanks — I brought my own reusable bag.",
                    "exampleVi": "Không cần túi đâu, cảm ơn — tôi có mang sẵn túi tái sử dụng rồi."
                },
                {
                    "id": "vocab-s3-8",
                    "word": "loyalty card",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈlɔɪəlti kɑːrd/",
                    "meaningVi": "thẻ tích điểm thành viên (kèm receipt: hóa đơn)",
                    "synonyms": ["rewards card (thẻ tích thưởng)", "membership card (thẻ thành viên)"],
                    "antonyms": [],
                    "collocations": [
                        "scan your loyalty card: quét thẻ thành viên tích điểm",
                        "print the receipt: in hóa đơn"
                    ],
                    "exampleEn": "Don't forget to scan your loyalty card before tapping to pay!",
                    "exampleVi": "Đừng quên quét thẻ thành viên trước khi chạm thẻ thanh toán nhé!"
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Store Associate",
                    "textEn": "Hi! Can I help you find anything in the store today?",
                    "textVi": "Chào bạn! Hôm nay tôi có thể giúp bạn tìm món gì trong siêu thị không ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Shopper",
                    "textEn": "Yes, please! Which aisle are the organic milk and free-range eggs in?",
                    "textVi": "Vâng, nhờ bạn chút! Sữa hữu cơ với trứng gà thả vườn nằm ở dãy hàng số mấy vậy?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Store Associate",
                    "textEn": "Those are in aisle 5, right past the fresh produce section. Just double-check the best-before date on the milk — we just restocked the back row this morning.",
                    "textVi": "Ở dãy số 5 ạ, ngay qua khu nông sản tươi một chút. Bạn nhớ xem kỹ hạn dùng ngon nhất trên hộp sữa nhé — sáng nay bên tôi vừa xếp hàng mới ở hàng phía sau."
                },
                {
                    "speaker": "user",
                    "roleName": "Shopper",
                    "textEn": "Great tip, thanks! Oh, and for these avocados and apples, do I need to weigh them here or at the register?",
                    "textVi": "Mẹo hay quá, cảm ơn bạn! À, còn chỗ bơ với táo này thì tôi tự cân ở đây hay ra quầy mới cân ạ?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Store Associate",
                    "textEn": "Apples are priced per kilo, so you can weigh them right at the self-checkout scale. Avocados are priced each, so just scan the sticker.",
                    "textVi": "Táo tính tiền theo ký nên bạn có thể đặt lên cân ngay tại quầy tự thanh toán. Còn bơ tính theo quả nên chỉ cần quét tem mã vạch thôi ạ."
                },
                {
                    "speaker": "user",
                    "roleName": "Shopper",
                    "textEn": "Got it! Let me head to self-checkout. Wait — the machine is beeping because I put my reusable bag on the scale.",
                    "textVi": "Hiểu rồi! Để tôi ra quầy tự thanh toán. Ơ — máy kêu bíp vì tôi đặt túi vải mang theo lên cân mất rồi."
                },
                {
                    "speaker": "ai",
                    "roleName": "Store Associate",
                    "textEn": "No worries, let me tap 'Own Bag' for you! Do you have a loyalty card to scan before you pay?",
                    "textVi": "Không sao đâu, để tôi bấm nút 'Túi cá nhân' giúp bạn! Bạn có thẻ thành viên để quét tích điểm trước khi thanh toán không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Shopper",
                    "textEn": "Yep, just scanned it on my phone! Paid by card — I'll grab my receipt and I'm all set. Thanks so much!",
                    "textVi": "Có đây, tôi vừa quét trên điện thoại rồi! Đã chạm thẻ xong — tôi lấy hóa đơn là xong xuôi. Cảm ơn bạn nhiều nhé!"
                }
            ],
            "suggestedHints": [
                "Excuse me, which aisle is the fresh produce / dairy section in?",
                "Do you carry organic milk and free-range eggs?",
                "Should I weigh these fruits here or at the self-checkout?",
                "I brought my own reusable bag, and I'd like to scan my loyalty card."
            ]
        }
    ],
    "appendix": """## 📚 Phụ lục: Tổng hợp Mẫu câu & Từ vựng Mua Sắm Thực Tế

### 1. 🎧 Cửa hàng Công nghệ (Tech & Electronics)
- **specs** (`/speks/`): thông số kỹ thuật — *"Can you walk me through the battery specs?"*
- **compatible with** (`/kəmˈpætəbl wɪð/`): tương thích với — *"Is this fast charger compatible with my laptop?"*
- **display model** (`/dɪˈspleɪ ˈmɑːdl/`): máy trưng bày — *"Can I test the display model first?"*
- **in stock / out of stock**: còn hàng / hết hàng — *"Do you have the matte black version in stock?"*
- **trade-in** (`/ˈtreɪd ɪn/`): thu cũ đổi mới — *"Do you offer a trade-in for old devices?"*
- **warranty** (`/ˈwɔːrənti/`): bảo hành — *"Does this come with an international warranty?"*
- **return policy**: chính sách đổi trả — *"What's your return policy if there's a hardware issue?"*
- **tax refund**: hoàn thuế du lịch — *"Could you process a tax refund form for me?"*

### 2. 💄 Cửa hàng Mỹ phẩm (Cosmetics & Skincare)
- **sensitive / combination skin**: da nhạy cảm / da hỗn hợp
- **fragrance-free** (`/ˈfreɪɡrəns friː/`): không hương liệu
- **non-comedogenic** (`/ˌnɑːn kəˌmiːdəˈdʒenɪk/`): không gây bít tắc lỗ chân lông
- **tester / sample**: hàng dùng thử tại quầy / gói mẫu thử tặng kèm
- **patch test** (`/pætʃ test/`): thử kích ứng trên cổ tay / vùng da nhỏ
- **shade** (`/ʃeɪd/`): tông màu (kem nền, son) — *"Could you help me find my shade?"*
- **travel-size** (`/ˈtrævl saɪz/`): cỡ nhỏ du lịch (<100ml mang lên máy bay)
- **expiry date / shelf life**: hạn sử dụng / thời hạn bảo quản

### 3. 🛒 Siêu thị Thực phẩm (Supermarket & Groceries)
- **aisle** (`/aɪl/`): dãy hàng / lối đi — *"Which aisle are the organic eggs in?"*
- **produce** (`/ˈprɑːduːs/`): nông sản tươi sống (rau củ quả)
- **organic / free-range**: hữu cơ / chăn thả tự nhiên
- **best-before date / use-by date**: hạn dùng ngon nhất / hạn chót an toàn
- **weigh / per kilo**: cân trọng lượng / tính theo kg
- **self-checkout**: quầy tự thanh toán
- **reusable bag**: túi vải / túi tái sử dụng mang theo
- **loyalty card / receipt**: thẻ tích điểm thành viên / hóa đơn
"""
}
