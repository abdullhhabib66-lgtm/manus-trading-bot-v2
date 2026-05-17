# Manus Core Absolute V2 - Trading Bot

هذا البوت هو نظام تداول آلي يعتمد على Binance و Telegram.

## الإعداد للنشر على Render

لجعل البوت يعمل 24 ساعة على Render، يجب إضافة متغيرات البيئة التالية في إعدادات Render:

1. `TELEGRAM_TOKEN`: توكن البوت الخاص بك من BotFather.
2. `TELEGRAM_USER_ID`: معرف التليجرام الخاص بك (ID).
3. `BINANCE_API_KEY`: مفتاح API من بينانس.
4. `BINANCE_API_SECRET`: المفتاح السري API من بينانس.

## طريقة التشغيل
يستخدم المشروع ملف `Procfile` لتحديد أمر التشغيل على Render كـ `worker`.
