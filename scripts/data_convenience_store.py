# -*- coding: utf-8 -*-
"""Convenience Store topic definition with natural 3-part conversation flow (A2-B1)."""

CONVENIENCE_STORE_DATA = {
    "id": "convenience_store",
    "titleEn": "At the Convenience Store",
    "titleVi": "Tại Cửa Hàng Tiện Lợi",
    "icon": "🏪",
    "description": "Luyện giao tiếp tại cửa hàng tiện lợi: hâm nóng đồ ăn, gọi combo và xin dụng cụ ăn uống, nhận bưu phẩm, nạp tiền điện thoại, đóng hóa đơn, tích điểm và thanh toán không chạm.",
    "scenarios": [
        {
            "id": "convenience-store-freetalk",
            "order": 0,
            "section": "🌟 THỰC CHIẾN TỰ DO (OPEN ROLEPLAY)",
            "titleEn": "Convenience Store Free Talk (Không Giới Hạn)",
            "titleVi": "Thực chiến cửa hàng tiện lợi tự do",
            "situation": "Phòng thực chiến tự do: AI đóng vai Quản lý cửa hàng / Thu ngân trưởng (Store Manager / Senior Cashier). Bạn có thể mua đồ ăn nóng, nhờ hâm nóng bằng lò vi sóng, nhận hàng gửi tại quầy, nạp tiền điện thoại, đóng hóa đơn hoặc thanh toán không chạm!",
            "isFreeTalk": True,
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Store Manager",
                    "titleEn": "Store Manager / Senior Cashier",
                    "titleVi": "Quản lý cửa hàng / Thu ngân trưởng",
                    "avatar": "🏪"
                },
                "user": {
                    "id": "user",
                    "name": "Customer",
                    "titleEn": "Customer",
                    "titleVi": "Khách hàng (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hi! Welcome to 24/7 Quick Mart. How can I help you today?",
            "initialMessageVi": "Chào bạn! Chào mừng đến với 24/7 Quick Mart. Hôm nay mình cần gì ạ?",
            "vocabulary": [
                {
                    "id": "vocab-cs0-1",
                    "word": "microwave",
                    "partOfSpeech": "n, v",
                    "ipa": "/ˈmaɪkrəweɪv/",
                    "meaningVi": "lò vi sóng / hâm nóng bằng lò vi sóng",
                    "synonyms": ["heat up (làm nóng)"],
                    "antonyms": ["freeze (làm đông)"],
                    "collocations": [
                        "put it in the microwave: cho vào lò vi sóng",
                        "microwave it for a minute: quay lò vi sóng 1 phút"
                    ],
                    "exampleEn": "Can I use the microwave to heat up my lunch?",
                    "exampleVi": "Tôi dùng lò vi sóng để hâm nóng bữa trưa được không?"
                },
                {
                    "id": "vocab-cs0-2",
                    "word": "pickup code",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈpɪkʌp koʊd/",
                    "meaningVi": "mã nhận hàng",
                    "synonyms": ["order code (mã đơn hàng)"],
                    "antonyms": [],
                    "collocations": [
                        "show your pickup code: đưa mã nhận hàng",
                        "enter the pickup code: nhập mã nhận hàng"
                    ],
                    "exampleEn": "Here is my pickup code on my phone.",
                    "exampleVi": "Đây là mã nhận hàng trên điện thoại của tôi ạ."
                },
                {
                    "id": "vocab-cs0-3",
                    "word": "e-wallet",
                    "partOfSpeech": "n",
                    "ipa": "/ˈiː wɑːlɪt/",
                    "meaningVi": "ví điện tử",
                    "synonyms": ["mobile wallet (ví trên điện thoại)"],
                    "antonyms": ["cash (tiền mặt)"],
                    "collocations": [
                        "pay by e-wallet: thanh toán bằng ví điện tử",
                        "scan with an e-wallet: quét bằng ví điện tử"
                    ],
                    "exampleEn": "Can I pay with my e-wallet here?",
                    "exampleVi": "Ở đây có thanh toán bằng ví điện tử được không?"
                },
                {
                    "id": "vocab-cs0-4",
                    "word": "utensils",
                    "partOfSpeech": "n",
                    "ipa": "/juːˈtensəlz/",
                    "meaningVi": "dụng cụ ăn uống (đũa, thìa, nĩa)",
                    "synonyms": ["cutlery (dao nĩa ăn uống)"],
                    "antonyms": [],
                    "collocations": [
                        "plastic utensils: bộ dụng cụ ăn bằng nhựa",
                        "need any utensils: có cần dụng cụ ăn uống không"
                    ],
                    "exampleEn": "Do you need any utensils with your food?",
                    "exampleVi": "Bạn có cần lấy thêm dụng cụ ăn uống không?"
                }
            ],
            "sampleDialogue": [],
            "suggestedHints": [
                "Hi! Could you heat up this bento box for me?",
                "Can I get chopsticks and a napkin, please?",
                "I'm here to pick up a package. Here's my pickup code.",
                "Can I top up my phone and pay this bill?",
                "Can I tap to pay with my e-wallet?"
            ]
        },
        {
            "id": "convenience-store-hot-food",
            "order": 1,
            "section": "🍱 Quầy Đồ Ăn Nóng & Hâm Nóng (Hot Food Counter & Reheating)",
            "titleEn": "Hot Food Counter & Reheating",
            "titleVi": "Quầy đồ ăn nóng & Hâm nóng đồ ăn",
            "situation": "Khách đến quầy nhờ nhân viên hâm nóng hộp cơm, gọi thêm combo cơm nắm trà đá, và xin đũa, khăn giấy cùng dụng cụ ăn uống.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Cashier",
                    "titleEn": "Cashier / Store Staff",
                    "titleVi": "Nhân viên cửa hàng",
                    "avatar": "🏪"
                },
                "user": {
                    "id": "user",
                    "name": "Customer",
                    "titleEn": "Customer",
                    "titleVi": "Khách hàng (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hi there! Can I help you with anything?",
            "initialMessageVi": "Chào bạn! Mình cần giúp gì không ạ?",
            "vocabulary": [
                {
                    "id": "vocab-cs1-1",
                    "word": "heat up",
                    "partOfSpeech": "phr v",
                    "ipa": "/hiːt ʌp/",
                    "meaningVi": "hâm nóng, làm nóng",
                    "synonyms": ["warm up (làm ấm)"],
                    "antonyms": ["cool down (làm nguội)"],
                    "collocations": [
                        "heat up my food: hâm nóng đồ ăn của tôi",
                        "heat it up in the microwave: hâm nóng bằng lò vi sóng"
                    ],
                    "exampleEn": "Could you heat up this rice box for me?",
                    "exampleVi": "Bạn hâm nóng hộp cơm này giúp mình được không?"
                },
                {
                    "id": "vocab-cs1-2",
                    "word": "counter",
                    "partOfSpeech": "n",
                    "ipa": "/ˈkaʊntər/",
                    "meaningVi": "quầy thu ngân / quầy phục vụ",
                    "synonyms": ["checkout desk (quầy thanh toán)"],
                    "antonyms": [],
                    "collocations": [
                        "at the counter: tại quầy",
                        "hot food counter: quầy đồ ăn nóng"
                    ],
                    "exampleEn": "Please wait right here at the counter.",
                    "exampleVi": "Bạn vui lòng đợi ngay tại quầy nhé."
                },
                {
                    "id": "vocab-cs1-3",
                    "word": "combo",
                    "partOfSpeech": "n",
                    "ipa": "/ˈkɑːmboʊ/",
                    "meaningVi": "gói kết hợp (đồ ăn + đồ uống giá ưu đãi)",
                    "synonyms": ["meal deal (suất ăn ưu đãi)"],
                    "antonyms": ["single item (món lẻ)"],
                    "collocations": [
                        "lunch combo: combo bữa trưa",
                        "get the combo: chọn mua theo combo"
                    ],
                    "exampleEn": "The rice ball and iced tea combo saves you two dollars!",
                    "exampleVi": "Combo cơm nắm và trà đá giúp bạn tiết kiệm được 2 đô đấy!"
                },
                {
                    "id": "vocab-cs1-4",
                    "word": "chopsticks",
                    "partOfSpeech": "n (pl)",
                    "ipa": "/ˈtʃɑːpstɪks/",
                    "meaningVi": "đôi đũa",
                    "synonyms": [],
                    "antonyms": [],
                    "collocations": [
                        "a pair of chopsticks: một đôi đũa",
                        "wooden chopsticks: đũa gỗ"
                    ],
                    "exampleEn": "Could I have a pair of chopsticks, please?",
                    "exampleVi": "Cho mình xin một đôi đũa nhé."
                },
                {
                    "id": "vocab-cs1-5",
                    "word": "napkin",
                    "partOfSpeech": "n",
                    "ipa": "/ˈnæpkɪn/",
                    "meaningVi": "khăn giấy ăn",
                    "synonyms": ["tissue (giấy ăn)"],
                    "antonyms": [],
                    "collocations": [
                        "some napkins: vài tờ khăn giấy",
                        "grab a napkin: lấy một tờ khăn giấy"
                    ],
                    "exampleEn": "Here are some napkins for you.",
                    "exampleVi": "Khăn giấy của bạn đây ạ."
                },
                {
                    "id": "vocab-cs1-6",
                    "word": "utensils",
                    "partOfSpeech": "n (pl)",
                    "ipa": "/juːˈtensəlz/",
                    "meaningVi": "dụng cụ ăn uống (thìa, dĩa, đũa)",
                    "synonyms": ["fork and spoon (nĩa và thìa)"],
                    "antonyms": [],
                    "collocations": [
                        "extra utensils: thêm dụng cụ ăn uống",
                        "utensils in the bag: dụng cụ ăn trong túi"
                    ],
                    "exampleEn": "Can I get some extra utensils? I'm eating with a friend.",
                    "exampleVi": "Cho mình xin thêm ít dụng cụ ăn uống nhé? Mình ăn cùng bạn."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Hi there! Can I help you with anything?",
                    "textVi": "Chào bạn! Mình cần giúp gì không ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Hey! Could you heat up this chicken rice box for me?",
                    "textVi": "Chào bạn! Bạn hâm nóng hộp cơm gà này giúp mình được không?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Sure thing! Do you want it really hot or just warm?",
                    "textVi": "Được chứ ạ! Bạn muốn hâm nóng kỹ hay ấm vừa thôi?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Nice and hot, please. Also, can I get the sandwich and iced tea combo from the counter?",
                    "textVi": "Nóng kỹ một chút nhé. À, cho mình lấy thêm combo bánh mì kẹp và trà đá ở quầy nữa nha."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Got it! That combo is a great deal. Let me put your rice box in the microwave.",
                    "textVi": "Okie bạn! Combo đó hời lắm luôn. Để mình bỏ hộp cơm vào lò vi sóng nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Thanks! Should I wait right here at the counter?",
                    "textVi": "Cảm ơn nhé! Mình đứng đợi ngay ở quầy luôn à?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Yes, just one minute. Do you need chopsticks or a fork?",
                    "textVi": "Vâng, khoảng một phút thôi ạ. Bạn cần đũa hay nĩa không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Chopsticks and a napkin, please. Maybe some extra utensils too—I'm eating with a friend.",
                    "textVi": "Cho mình xin đũa với khăn giấy nhé. Thêm ít dụng cụ ăn uống nữa nha, mình ăn cùng bạn."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "No problem! Here's your hot food, your combo, and the utensils. Careful, the box is hot!",
                    "textVi": "Không vấn đề gì ạ! Đồ ăn nóng, combo và dụng cụ ăn của bạn đây. Cẩn thận hộp hơi nóng nha!"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Awesome, thank you so much!",
                    "textVi": "Tuyệt quá, cảm ơn bạn nhiều nhé!"
                }
            ],
            "suggestedHints": [
                "Could you heat up this rice box for me?",
                "Can I get the sandwich and iced tea combo?",
                "Chopsticks and a napkin, please.",
                "Can I get some extra utensils too?",
                "Should I wait right here at the counter?"
            ]
        },
        {
            "id": "convenience-store-pickup-topup",
            "order": 2,
            "section": "📦 Nhận Hàng & Nạp Tiền / Đóng Hóa Đơn (Parcel Pickup & Top-Up Services)",
            "titleEn": "Parcel Pickup & Top-Up Services",
            "titleVi": "Nhận bưu phẩm & Nạp tiền / Đóng hóa đơn",
            "situation": "Khách đến cửa hàng nhận gói hàng đặt online bằng mã nhận hàng và giấy tờ tùy thân, sau đó nạp tiền điện thoại và quét mã vạch đóng tiền điện.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Cashier",
                    "titleEn": "Cashier / Store Staff",
                    "titleVi": "Nhân viên cửa hàng",
                    "avatar": "🏪"
                },
                "user": {
                    "id": "user",
                    "name": "Customer",
                    "titleEn": "Customer",
                    "titleVi": "Khách hàng (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hello! What can I do for you today?",
            "initialMessageVi": "Chào bạn! Hôm nay mình cần làm dịch vụ gì ạ?",
            "vocabulary": [
                {
                    "id": "vocab-cs2-1",
                    "word": "pick up",
                    "partOfSpeech": "phr v",
                    "ipa": "/pɪk ʌp/",
                    "meaningVi": "lấy, nhận (hàng hóa, bưu phẩm)",
                    "synonyms": ["collect (nhận lấy)"],
                    "antonyms": ["drop off (gửi đi)"],
                    "collocations": [
                        "pick up a package: nhận một gói hàng",
                        "here to pick up: đến để nhận hàng"
                    ],
                    "exampleEn": "I'm here to pick up my online order.",
                    "exampleVi": "Mình đến để nhận đơn hàng đặt online."
                },
                {
                    "id": "vocab-cs2-2",
                    "word": "package",
                    "partOfSpeech": "n",
                    "ipa": "/ˈpækɪdʒ/",
                    "meaningVi": "gói hàng, bưu kiện",
                    "synonyms": ["parcel (bưu phẩm)"],
                    "antonyms": [],
                    "collocations": [
                        "small package: gói hàng nhỏ",
                        "check your package: kiểm tra gói hàng của bạn"
                    ],
                    "exampleEn": "Here's your package! Please sign here.",
                    "exampleVi": "Gói hàng của bạn đây ạ! Ký tên vào đây giúp mình nhé."
                },
                {
                    "id": "vocab-cs2-3",
                    "word": "pickup code",
                    "partOfSpeech": "n phr",
                    "ipa": "/ˈpɪkʌp koʊd/",
                    "meaningVi": "mã nhận hàng",
                    "synonyms": ["collection code (mã lấy hàng)"],
                    "antonyms": [],
                    "collocations": [
                        "show your pickup code: đưa mã nhận hàng",
                        "check the pickup code: kiểm tra mã nhận hàng"
                    ],
                    "exampleEn": "Do you have your pickup code ready?",
                    "exampleVi": "Bạn có sẵn mã nhận hàng ở đó chưa ạ?"
                },
                {
                    "id": "vocab-cs2-4",
                    "word": "ID",
                    "partOfSpeech": "n",
                    "ipa": "/ˌaɪ ˈdiː/",
                    "meaningVi": "giấy tờ tùy thân (CCCD / hộ chiếu)",
                    "synonyms": ["ID card (thẻ căn cước)"],
                    "antonyms": [],
                    "collocations": [
                        "show your ID: xuất trình giấy tờ tùy thân",
                        "check your ID: kiểm tra giấy tờ"
                    ],
                    "exampleEn": "Can I see your ID, please?",
                    "exampleVi": "Cho mình xem giấy tờ tùy thân của bạn với ạ?"
                },
                {
                    "id": "vocab-cs2-5",
                    "word": "top up",
                    "partOfSpeech": "phr v",
                    "ipa": "/tɑːp ʌp/",
                    "meaningVi": "nạp thêm tiền (vào điện thoại, thẻ)",
                    "synonyms": ["add credit (nạp tiền)"],
                    "antonyms": [],
                    "collocations": [
                        "top up my phone: nạp tiền điện thoại",
                        "top up twenty dollars: nạp thêm 20 đô"
                    ],
                    "exampleEn": "Can I top up my phone card here?",
                    "exampleVi": "Mình nạp tiền điện thoại ở đây được không?"
                },
                {
                    "id": "vocab-cs2-6",
                    "word": "bill",
                    "partOfSpeech": "n",
                    "ipa": "/bɪl/",
                    "meaningVi": "hóa đơn (điện, nước, mạng)",
                    "synonyms": ["utility bill (hóa đơn dịch vụ)"],
                    "antonyms": [],
                    "collocations": [
                        "pay a bill: thanh toán hóa đơn",
                        "electric bill: hóa đơn tiền điện"
                    ],
                    "exampleEn": "I also need to pay my electric bill.",
                    "exampleVi": "Mình cũng cần đóng hóa đơn tiền điện nữa."
                },
                {
                    "id": "vocab-cs2-7",
                    "word": "barcode",
                    "partOfSpeech": "n",
                    "ipa": "/ˈbɑːrkoʊd/",
                    "meaningVi": "mã vạch",
                    "synonyms": [],
                    "antonyms": [],
                    "collocations": [
                        "scan the barcode: quét mã vạch",
                        "barcode on the bill: mã vạch trên hóa đơn"
                    ],
                    "exampleEn": "Let me scan the barcode on your bill.",
                    "exampleVi": "Để mình quét mã vạch trên hóa đơn của bạn nhé."
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Hello! What can I do for you today?",
                    "textVi": "Chào bạn! Hôm nay mình cần làm dịch vụ gì ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Hi! I'm here to pick up a package.",
                    "textVi": "Chào bạn! Mình đến để nhận một gói hàng."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Sure! Do you have your pickup code and ID?",
                    "textVi": "Vâng ạ! Bạn có sẵn mã nhận hàng và giấy tờ tùy thân không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Yep, here's the pickup code on my phone and my ID.",
                    "textVi": "Có đây ạ, mã nhận hàng trên điện thoại và căn cước của mình đây."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Let me check... Found it! Here's your package. Just sign right here, please.",
                    "textVi": "Để mình kiểm tra... Thấy rồi ạ! Gói hàng của bạn đây. Bạn ký tên vào đây giúp mình nhé."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Done! Oh, can I also top up my phone and pay an electric bill?",
                    "textVi": "Xong rồi! À, mình nạp tiền điện thoại với đóng hóa đơn tiền điện luôn được không?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Of course! How much do you want to top up?",
                    "textVi": "Được chứ ạ! Bạn muốn nạp bao nhiêu tiền vào điện thoại?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Twenty dollars, please. And here's the barcode for my electric bill.",
                    "textVi": "Nạp 20 đô nhé. Còn đây là mã vạch hóa đơn tiền điện của mình."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Got it! Let me scan the barcode first... All set! Both are done.",
                    "textVi": "Rồi ạ! Để mình quét mã vạch trước... Xong hết rồi nha! Cả hai đều đã thanh toán."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "That was so fast. Thanks a lot!",
                    "textVi": "Nhanh quá luôn. Cảm ơn bạn nhiều nhé!"
                }
            ],
            "suggestedHints": [
                "Hi! I'm here to pick up a package.",
                "Here's the pickup code on my phone and my ID.",
                "Can I also top up my phone?",
                "I'd like to pay my electric bill.",
                "Here's the barcode on my bill."
            ]
        },
        {
            "id": "convenience-store-checkout",
            "order": 3,
            "section": "💳 Thanh Toán Không Chạm & Túi Đựng (Checkout, Contactless Payment & Bag)",
            "titleEn": "Checkout, Contactless Payment & Bag",
            "titleVi": "Thanh toán không chạm, tích điểm & túi đựng",
            "situation": "Khách mang đồ ra quầy thanh toán, đưa mã vạch app tích điểm, từ chối lấy túi nilon vì đã mang túi riêng, định chạm thanh toán ví điện tử nhưng điện thoại hết pin nên trả tiền mặt và nhận tiền thừa cùng hóa đơn.",
            "defaultRoles": {
                "ai": {
                    "id": "ai",
                    "name": "Cashier",
                    "titleEn": "Cashier / Store Staff",
                    "titleVi": "Nhân viên thu ngân",
                    "avatar": "🏪"
                },
                "user": {
                    "id": "user",
                    "name": "Customer",
                    "titleEn": "Customer",
                    "titleVi": "Khách hàng (Bạn)",
                    "avatar": "👤"
                }
            },
            "initialMessageEn": "Hello! Is that everything for you today?",
            "initialMessageVi": "Chào bạn! Hôm nay mình lấy bấy nhiêu thôi đúng không ạ?",
            "vocabulary": [
                {
                    "id": "vocab-cs3-1",
                    "word": "scan",
                    "partOfSpeech": "v",
                    "ipa": "/skæn/",
                    "meaningVi": "quét (mã vạch, sản phẩm)",
                    "synonyms": ["read the code (đọc mã)"],
                    "antonyms": [],
                    "collocations": [
                        "scan my app: quét ứng dụng của tôi",
                        "scan the items: quét mã sản phẩm"
                    ],
                    "exampleEn": "Can you scan my store app for points?",
                    "exampleVi": "Bạn quét app cửa hàng giúp mình để tích điểm nhé?"
                },
                {
                    "id": "vocab-cs3-2",
                    "word": "points",
                    "partOfSpeech": "n (pl)",
                    "ipa": "/pɔɪnts/",
                    "meaningVi": "điểm thưởng / điểm tích lũy",
                    "synonyms": ["member points (điểm thành viên)"],
                    "antonyms": [],
                    "collocations": [
                        "collect points: tích điểm",
                        "use your points: dùng điểm thưởng"
                    ],
                    "exampleEn": "Do you have a phone number for points?",
                    "exampleVi": "Bạn có số điện thoại để tích điểm không ạ?"
                },
                {
                    "id": "vocab-cs3-3",
                    "word": "bag",
                    "partOfSpeech": "n",
                    "ipa": "/bæɡ/",
                    "meaningVi": "túi đựng đồ",
                    "synonyms": ["shopping bag (túi mua hàng)"],
                    "antonyms": [],
                    "collocations": [
                        "need a bag: cần túi đựng không",
                        "bring my own bag: mang túi riêng"
                    ],
                    "exampleEn": "No thanks, I brought my own bag.",
                    "exampleVi": "Không cần đâu, mình mang túi riêng rồi."
                },
                {
                    "id": "vocab-cs3-4",
                    "word": "contactless",
                    "partOfSpeech": "adj",
                    "ipa": "/ˈkɑːntæktləs/",
                    "meaningVi": "không chạm (thanh toán chạm thẻ/điện thoại)",
                    "synonyms": ["touch-free (không tiếp xúc)"],
                    "antonyms": ["cash payment (thanh toán tiền mặt)"],
                    "collocations": [
                        "contactless payment: thanh toán không chạm",
                        "contactless card: thẻ thanh toán không chạm"
                    ],
                    "exampleEn": "Do you take contactless payment?",
                    "exampleVi": "Bên mình có nhận thanh toán không chạm không?"
                },
                {
                    "id": "vocab-cs3-5",
                    "word": "tap to pay",
                    "partOfSpeech": "phr",
                    "ipa": "/tæp tə peɪ/",
                    "meaningVi": "chạm để thanh toán",
                    "synonyms": ["tap your card/phone (chạm thẻ/điện thoại)"],
                    "antonyms": [],
                    "collocations": [
                        "tap to pay on the screen: chạm thanh toán trên màn hình",
                        "just tap to pay: chỉ cần chạm để trả tiền"
                    ],
                    "exampleEn": "Just tap to pay right here on the screen.",
                    "exampleVi": "Bạn chỉ cần chạm để thanh toán ngay trên màn hình này nhé."
                },
                {
                    "id": "vocab-cs3-6",
                    "word": "e-wallet",
                    "partOfSpeech": "n",
                    "ipa": "/ˈiː wɑːlɪt/",
                    "meaningVi": "ví điện tử",
                    "synonyms": ["digital wallet (ví số)"],
                    "antonyms": ["cash (tiền mặt)"],
                    "collocations": [
                        "pay with an e-wallet: trả bằng ví điện tử",
                        "open my e-wallet: mở ví điện tử"
                    ],
                    "exampleEn": "I usually pay with my e-wallet.",
                    "exampleVi": "Mình thường thanh toán bằng ví điện tử."
                },
                {
                    "id": "vocab-cs3-7",
                    "word": "change",
                    "partOfSpeech": "n",
                    "ipa": "/tʃeɪndʒ/",
                    "meaningVi": "tiền thừa, tiền thối lại",
                    "synonyms": [],
                    "antonyms": [],
                    "collocations": [
                        "here's your change: tiền thừa của bạn đây",
                        "keep the change: giữ lại tiền thừa nhé"
                    ],
                    "exampleEn": "Here's your change—eleven dollars and fifty cents.",
                    "exampleVi": "Tiền thừa của bạn đây ạ—11 đô 50 xu."
                },
                {
                    "id": "vocab-cs3-8",
                    "word": "receipt",
                    "partOfSpeech": "n",
                    "ipa": "/rɪˈsiːt/",
                    "meaningVi": "hóa đơn, biên lai",
                    "synonyms": ["bill (tờ tính tiền)"],
                    "antonyms": [],
                    "collocations": [
                        "want your receipt: có lấy hóa đơn không",
                        "keep the receipt: giữ lại hóa đơn"
                    ],
                    "exampleEn": "Would you like your receipt?",
                    "exampleVi": "Bạn có lấy hóa đơn không ạ?"
                }
            ],
            "sampleDialogue": [
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Hello! Is that everything for you today?",
                    "textVi": "Chào bạn! Hôm nay mình lấy bấy nhiêu thôi đúng không ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Yes, just these snacks and a bottle of water.",
                    "textVi": "Vâng, chỉ mấy gói bim bim này với một chai nước thôi ạ."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Do you have our store app or a phone number for points?",
                    "textVi": "Bạn có app cửa hàng hay số điện thoại để tích điểm không ạ?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Yes, I have the app! Can you scan this?",
                    "textVi": "Có ạ, mình có app đây! Bạn quét mã này giúp mình nhé?"
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Got it, you've got your points! Would you like a bag?",
                    "textVi": "Rồi ạ, bạn đã được cộng điểm nha! Bạn có cần túi đựng không?"
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "No thanks, I brought my own bag.",
                    "textVi": "Không cần đâu, mình mang túi riêng rồi."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "Awesome! Your total is eight dollars and fifty cents. We take contactless payment too—just tap to pay.",
                    "textVi": "Tuyệt quá! Tổng của bạn là 8 đô 50 xu ạ. Bên mình có nhận thanh toán không chạm luôn—chỉ cần chạm để trả tiền thôi."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Oh, I wanted to use my e-wallet, but my phone just died! Here's a twenty-dollar bill instead.",
                    "textVi": "Ôi, mình định dùng ví điện tử mà điện thoại vừa hết pin mất rồi! Thôi gửi bạn tờ 20 đô tiền mặt nhé."
                },
                {
                    "speaker": "ai",
                    "roleName": "Cashier",
                    "textEn": "No worries at all! Here's your change—eleven dollars and fifty cents—and your receipt.",
                    "textVi": "Không sao đâu ạ! Tiền thừa của bạn đây—11 đô 50 xu—với hóa đơn của bạn nha."
                },
                {
                    "speaker": "user",
                    "roleName": "Customer",
                    "textEn": "Thanks! Have a great day!",
                    "textVi": "Cảm ơn nhé! Chúc bạn một ngày vui vẻ!"
                }
            ],
            "suggestedHints": [
                "Can you scan my store app for points?",
                "No thanks, I brought my own bag.",
                "Do you take contactless payment?",
                "Can I tap to pay with my e-wallet?",
                "Can I have my receipt, please?"
            ]
        }
    ],
    "appendix": """## 📋 BẢNG TRA CỨU MẪU CÂU GIAO TIẾP TẠI CỬA HÀNG TIỆN LỢI (ANH - VIỆT)

--- PHẦN 1: MẪU CÂU CỦA NHÂN VIÊN (STAFF) ---

1. Hi there! Can I help you with anything?
   - Chào bạn! Mình cần giúp gì không ạ?

2. Do you want it really hot or just warm?
   - Bạn muốn hâm nóng kỹ hay ấm vừa thôi?

3. Let me put it in the microwave for you.
   - Để mình bỏ vào lò vi sóng hâm nóng giúp bạn nhé.

4. Careful, the box is hot!
   - Cẩn thận hộp hơi nóng nha!

5. Do you need chopsticks, a spoon, or a napkin?
   - Bạn có cần đũa, thìa hay khăn giấy không?

6. Do you have your pickup code and ID?
   - Bạn có sẵn mã nhận hàng và giấy tờ tùy thân không?

7. Here's your package! Please sign right here.
   - Gói hàng của bạn đây ạ! Bạn ký tên vào đây giúp mình nhé.

8. How much do you want to top up?
   - Bạn muốn nạp bao nhiêu tiền ạ?

9. Let me scan the barcode on your bill.
   - Để mình quét mã vạch trên hóa đơn của bạn nhé.

10. Do you have our store app for points?
    - Bạn có app cửa hàng để tích điểm không ạ?

11. Would you like a bag?
    - Bạn có cần túi đựng không ạ?

12. We take contactless payment—just tap to pay on the screen.
    - Bên mình nhận thanh toán không chạm—chỉ cần chạm vào màn hình để trả tiền nhé.

13. Here's your change and your receipt.
    - Tiền thừa và hóa đơn của bạn đây ạ.


--- PHẦN 2: MẪU CÂU CỦA KHÁCH HÀNG (CUSTOMER) ---

1. Could you heat up this rice box for me?
   - Bạn hâm nóng hộp cơm này giúp mình được không?

2. Can I get the sandwich and iced tea combo?
   - Cho mình lấy combo bánh mì kẹp và trà đá nhé.

3. Chopsticks and a napkin, please.
   - Cho mình xin đũa với khăn giấy nhé.

4. Can I get some extra utensils too?
   - Cho mình xin thêm ít dụng cụ ăn uống nữa nhé?

5. Should I wait right here at the counter?
   - Mình đứng đợi ngay ở quầy luôn à?

6. I'm here to pick up a package.
   - Mình đến để nhận một gói hàng.

7. Here's my pickup code and my ID.
   - Đây là mã nhận hàng và giấy tờ tùy thân của mình.

8. Can I top up my phone and pay this bill?
   - Mình nạp tiền điện thoại với đóng hóa đơn này được không?

9. Can you scan my app for points?
   - Bạn quét app giúp mình để tích điểm nhé?

10. No thanks, I brought my own bag.
    - Không cần đâu, mình mang túi riêng rồi.

11. Can I tap to pay with my e-wallet?
    - Mình chạm thanh toán bằng ví điện tử được không?

12. Could I have my receipt, please?
    - Cho mình xin hóa đơn nhé.
"""
}
