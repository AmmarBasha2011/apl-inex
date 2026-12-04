"""مكتبة INEX للغة APL: أسماء عربية لمكتبة INEX Library (أمان، خوادم، قواعد بيانات، ملفات، ذكاء اصطناعي).

كود INEX الأصلي (الإصدار 1.0.1، MIT) منسوخ في المجلد INEX، والأسماء الإنجليزية شغالة زي ما هي.
"""

import os
import re

_HERE = os.path.dirname(os.path.abspath(__file__))

INEX_FUNCS = {
    "أمان": "INEX.Security.Security",
    "خادم_فلاسك": "INEX.Server.Server",
    "خادم_fastapi": "INEX.FastAPIServer.FastAPIServer",
    "قاعدة_inex": "INEX.Database.Database",
    "ذكاء_جيميني": "INEX.AI.AI.Gemini",
    "ذكاء_شات_جي_بي_تي": "INEX.AI.AI.ChatGPT",
    "ذكاء_ديب_سيك": "INEX.AI.AI.DeepSeek",
    "معلومات_عملة": "INEX.Crypto.Crypto.token_information",
    "احذف_ملف_inex": "INEX.Files.Files.delete_file",
    "افتح_ملف_inex": "INEX.Files.Files.open_file",
    "أنشئ_ملف_inex": "INEX.Files.Files.create_file",
    "احذف_كل_الملفات": "INEX.Files.Files.delete_all_files",
    "اطبع_حرف_حرف": "INEX.PrintStyle.PrintStyle.print_one",
    "اطبع_نص_متدرج": "INEX.PrintStyle.PrintStyle.print_all",
    "ترجم_نص": "INEX.Translate.Translate.translate_text",
    "افتح_موقع": "INEX.Websites.Websites.open_website",
    "شفّر_aes": "INEX.EnDeCrypt.EnDeCrypt.aes.encrypt",
    "فك_aes": "INEX.EnDeCrypt.EnDeCrypt.aes.decrypt",
    "شفّر_بلوفيش": "INEX.EnDeCrypt.EnDeCrypt.BlowFish.encrypt",
    "فك_بلوفيش": "INEX.EnDeCrypt.EnDeCrypt.BlowFish.decrypt",
    "شفّر_base64": "INEX.EnDeCrypt.EnDeCrypt.Base64.encrypt",
    "فك_base64": "INEX.EnDeCrypt.EnDeCrypt.Base64.decrypt",
    "شفّر_hex": "INEX.EnDeCrypt.EnDeCrypt.Hex.encrypt",
    "فك_hex": "INEX.EnDeCrypt.EnDeCrypt.Hex.decrypt",
    "أنشئ_فيديو_بسيط": "INEX.VideosCreator.VideosCreator.Basic.basic_video_creator",
    "أنشئ_ملف_init": "INEX.Libraries.Libraries.Basic.init_creator",
    "أنشئ_ملف_setup": "INEX.Libraries.Libraries.Basic.basic_setup_file_creator",
}

INEX_PATTERN = r"(?<![\w.\u0600-\u06FF])(" + "|".join(sorted(map(re.escape, INEX_FUNCS.keys()), key=len, reverse=True)) + r")\s*\("

INEX_METHODS = {
    "أنشئ_جدول": "create_table",
    "اجلب": "fetch",
    "مسار": "route_flask",
    "شغّل": "run",
    "أضف_نقطة_نهاية": "add_endpoint",
    "فعّل_cors": "add_cors",
    "شفّر_كلمة_سر": "hash_password",
    "تحقق_من_كلمة_السر": "verify_password",
    "أنشئ_توكن_jwt": "create_jwt_token",
    "تحقق_من_توكن_jwt": "verify_jwt_token",
    "شفّر_بيانات": "encrypt_data",
    "فك_تشفير_بيانات": "decrypt_data",
    "توكن_آمن": "generate_secure_token",
    "بصمة_ملف": "hash_file",
    "أنشئ_مفتاح_api": "create_api_key",
    "تحقق_من_مفتاح_api": "verify_api_key",
    "كلمة_سر_عشوائية": "generate_password",
    "قوة_كلمة_السر": "validate_password_strength",
    "شفّر_بمفتاح_عام": "encrypt_asymmetric",
    "فك_بمفتاح_خاص": "decrypt_asymmetric",
    "أنشئ_زوج_مفاتيح": "generate_key_pair",
    "اشتق_مفتاح": "derive_key",
    "نظّف_مدخل": "sanitize_input",
    "حد_الطلبات": "rate_limit_check",
    "تحقق_من_رابط": "validate_url",
    "تحقق_من_ip": "validate_ip",
    "رقم_عشوائي_مرة_واحدة": "generate_nonce",
    "بصمة_بيانات": "hash_data",
    "معرف_جلسة": "generate_session_id",
    "تحقق_من_نوع_ملف": "validate_file_type",
    "أكواد_احتياطية": "generate_backup_code",
    "أرسل_رسالة": "send_message",
    "محادثات": "get_conversations",
    "محادثة": "get_conversation",
    "أنشئ_محادثة": "create_conversation",
    "رد_على_محادثة": "reply_to_conversation",
    "رسائل_المحادثة": "get_messages",
    "رسالة_محادثة": "get_message",
    "احذف_محادثة": "delete_conversation",
    "احذف_رسالة": "delete_message",
    "أنشئ_دردشة": "create_chat",
    "دردشة_متدفقة": "stream_chat",
    "ولّد_نص": "generate_text",
    "ولّد_كود": "generate_code",
    "حلّل_كود": "analyze_code",
}

INEX_METHOD_PATTERN = r"\.(" + "|".join(sorted(map(re.escape, INEX_METHODS.keys()), key=len, reverse=True)) + r")\s*\("

IMPORT_CHECK = r"(?<![\w.])(?:INEX)\."
IMPORT_STATEMENT = "import sys; sys.path.insert(0, " + repr(_HERE) + "); import INEX"

INEX_HELP = [
    'م = أمان() ثم م.شفّر_كلمة_سر("123") — تشفير كلمة سر',
    'خ = خادم_فلاسك() ثم خ.مسار("/", "أهلا") ثم خ.شغّل() — خادم ويب',
]
