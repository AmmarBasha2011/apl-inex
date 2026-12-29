Last updated: 2026-12-04

# مكتبة INEX للغة APL

نسخة معرّبة من [INEX Library](https://github.com/AmmarBasha2011/inex_library) (الإصدار 1.0.1، رخصة MIT، INEX Team). كل الأسماء الإنجليزية الأصلية شغالة زي ما هي، وأضفنا أسماء عربية جنبها.

## التثبيت

```
عمار مكتبة تحميل inex
```

كود INEX الأصلي جوّه المجلد `INEX`، فمش محتاج `pip install inex-library`. تعديلين بس عليه: استيراد `Websites` في `Crypto.py` بقى نسبي (الأصل كان بيوقع `import INEX` كله)، وملفات INEX بتتحمّل عند أول استخدام، فنقص حزمة اختيارية (openai أو moviepy أو googletrans) مابيكسرش الباقي. python-jose (لدوال JWT) مش في المتطلبات، لأن آخر إصدار منها فيه ثغرة معروفة (PYSEC-2026-4298) ومفيش إصدار مصلّح، فسطّبها بنفسك لو محتاج JWT. الحزم الاختيارية بتتسطّب لوحدها بـ pip وقت ما تحتاجها.

## الاستخدام

```apl
م = أمان()
اطبع(م.شفّر_كلمة_سر("كلمتي"))
اطبع(م.كلمة_سر_عشوائية(20))
```

## الكلمات اللي بتضيفها

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `أمان` | `Security.Security` | دالة/صنف |
| `خادم_فلاسك` | `Server.Server` | دالة/صنف |
| `خادم_fastapi` | `FastAPIServer.FastAPIServer` | دالة/صنف |
| `قاعدة_inex` | `Database.Database` | دالة/صنف |
| `ذكاء_جيميني` | `AI.AI.Gemini` | دالة/صنف |
| `ذكاء_شات_جي_بي_تي` | `AI.AI.ChatGPT` | دالة/صنف |
| `ذكاء_ديب_سيك` | `AI.AI.DeepSeek` | دالة/صنف |
| `معلومات_عملة` | `Crypto.Crypto.token_information` | دالة/صنف |
| `احذف_ملف_inex` | `Files.Files.delete_file` | دالة/صنف |
| `افتح_ملف_inex` | `Files.Files.open_file` | دالة/صنف |
| `أنشئ_ملف_inex` | `Files.Files.create_file` | دالة/صنف |
| `احذف_كل_الملفات` | `Files.Files.delete_all_files` | دالة/صنف |
| `اطبع_حرف_حرف` | `PrintStyle.PrintStyle.print_one` | دالة/صنف |
| `اطبع_نص_متدرج` | `PrintStyle.PrintStyle.print_all` | دالة/صنف |
| `ترجم_نص` | `Translate.Translate.translate_text` | دالة/صنف |
| `افتح_موقع` | `Websites.Websites.open_website` | دالة/صنف |
| `شفّر_aes` | `EnDeCrypt.EnDeCrypt.aes.encrypt` | دالة/صنف |
| `فك_aes` | `EnDeCrypt.EnDeCrypt.aes.decrypt` | دالة/صنف |
| `شفّر_بلوفيش` | `EnDeCrypt.EnDeCrypt.BlowFish.encrypt` | دالة/صنف |
| `فك_بلوفيش` | `EnDeCrypt.EnDeCrypt.BlowFish.decrypt` | دالة/صنف |
| `شفّر_base64` | `EnDeCrypt.EnDeCrypt.Base64.encrypt` | دالة/صنف |
| `فك_base64` | `EnDeCrypt.EnDeCrypt.Base64.decrypt` | دالة/صنف |
| `شفّر_hex` | `EnDeCrypt.EnDeCrypt.Hex.encrypt` | دالة/صنف |
| `فك_hex` | `EnDeCrypt.EnDeCrypt.Hex.decrypt` | دالة/صنف |
| `أنشئ_فيديو_بسيط` | `VideosCreator.VideosCreator.Basic.basic_video_creator` | دالة/صنف |
| `أنشئ_ملف_init` | `Libraries.Libraries.Basic.init_creator` | دالة/صنف |
| `أنشئ_ملف_setup` | `Libraries.Libraries.Basic.basic_setup_file_creator` | دالة/صنف |
| `.أنشئ_جدول()` | `.create_table()` | دالة على الكائن |
| `.اجلب()` | `.fetch()` | دالة على الكائن |
| `.مسار()` | `.route_flask()` | دالة على الكائن |
| `.شغّل()` | `.run()` | دالة على الكائن |
| `.أضف_نقطة_نهاية()` | `.add_endpoint()` | دالة على الكائن |
| `.فعّل_cors()` | `.add_cors()` | دالة على الكائن |
| `.شفّر_كلمة_سر()` | `.hash_password()` | دالة على الكائن |
| `.تحقق_من_كلمة_السر()` | `.verify_password()` | دالة على الكائن |
| `.أنشئ_توكن_jwt()` | `.create_jwt_token()` | دالة على الكائن |
| `.تحقق_من_توكن_jwt()` | `.verify_jwt_token()` | دالة على الكائن |
| `.شفّر_بيانات()` | `.encrypt_data()` | دالة على الكائن |
| `.فك_تشفير_بيانات()` | `.decrypt_data()` | دالة على الكائن |
| `.توكن_آمن()` | `.generate_secure_token()` | دالة على الكائن |
| `.بصمة_ملف()` | `.hash_file()` | دالة على الكائن |
| `.أنشئ_مفتاح_api()` | `.create_api_key()` | دالة على الكائن |
| `.تحقق_من_مفتاح_api()` | `.verify_api_key()` | دالة على الكائن |
| `.كلمة_سر_عشوائية()` | `.generate_password()` | دالة على الكائن |
| `.قوة_كلمة_السر()` | `.validate_password_strength()` | دالة على الكائن |
| `.شفّر_بمفتاح_عام()` | `.encrypt_asymmetric()` | دالة على الكائن |
| `.فك_بمفتاح_خاص()` | `.decrypt_asymmetric()` | دالة على الكائن |
| `.أنشئ_زوج_مفاتيح()` | `.generate_key_pair()` | دالة على الكائن |
| `.اشتق_مفتاح()` | `.derive_key()` | دالة على الكائن |
| `.نظّف_مدخل()` | `.sanitize_input()` | دالة على الكائن |
| `.حد_الطلبات()` | `.rate_limit_check()` | دالة على الكائن |
| `.تحقق_من_رابط()` | `.validate_url()` | دالة على الكائن |
| `.تحقق_من_ip()` | `.validate_ip()` | دالة على الكائن |
| `.رقم_عشوائي_مرة_واحدة()` | `.generate_nonce()` | دالة على الكائن |
| `.بصمة_بيانات()` | `.hash_data()` | دالة على الكائن |
| `.معرف_جلسة()` | `.generate_session_id()` | دالة على الكائن |
| `.تحقق_من_نوع_ملف()` | `.validate_file_type()` | دالة على الكائن |
| `.أكواد_احتياطية()` | `.generate_backup_code()` | دالة على الكائن |
| `.أرسل_رسالة()` | `.send_message()` | دالة على الكائن |
| `.محادثات()` | `.get_conversations()` | دالة على الكائن |
| `.محادثة()` | `.get_conversation()` | دالة على الكائن |
| `.أنشئ_محادثة()` | `.create_conversation()` | دالة على الكائن |
| `.رد_على_محادثة()` | `.reply_to_conversation()` | دالة على الكائن |
| `.رسائل_المحادثة()` | `.get_messages()` | دالة على الكائن |
| `.رسالة_محادثة()` | `.get_message()` | دالة على الكائن |
| `.احذف_محادثة()` | `.delete_conversation()` | دالة على الكائن |
| `.احذف_رسالة()` | `.delete_message()` | دالة على الكائن |
| `.أنشئ_دردشة()` | `.create_chat()` | دالة على الكائن |
| `.دردشة_متدفقة()` | `.stream_chat()` | دالة على الكائن |
| `.ولّد_نص()` | `.generate_text()` | دالة على الكائن |
| `.ولّد_كود()` | `.generate_code()` | دالة على الكائن |
| `.حلّل_كود()` | `.analyze_code()` | دالة على الكائن |

أوامر النظام (إسبات، إعادة تشغيل، إيقاف، تسجيل خروج) ماتعرّبتش عمدًا، عشان مايتشغلش أمر مدمّر بالغلط.

## الرخصة

MIT. حقوق الكود الأصلي: INEX Team (2025). انظر `LICENSE`.
