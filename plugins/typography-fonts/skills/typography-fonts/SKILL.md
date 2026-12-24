---
name: typography-fonts
description: "الخطوط والطباعة العربية واللاتينية: اختيار الخط المناسب، مزاوجة الخطوط، الأوزان والأحجام، الترخيص، وتضمين الخطوط في المواقع وPDF وWord والعروض والصور، مع 15 خطًا عربيًا مجانيًا مرخّصًا OFL مضمّنًا وأداة عينات وتثبيت (Arabic fonts, typography, font pairing, font licensing, web fonts). استخدمها عند اختيار خط أو تنسيق نص أو تضمين خطوط في أي ملف."
---

# الخطوط والطباعة

## الخطوط المضمّنة (مجانية للاستخدام التجاري، رخصة SIL OFL)
Cairo، وTajawal، وIBM Plex Sans Arabic، وReadex Pro، وAlmarai، وNoto Naskh Arabic، وAmiri، وMarkazi Text، وNoto Kufi Arabic، وReem Kufi، وEl Messiri، وChanga، وLalezar، وAref Ruqaa، وBaloo Bhaijaan 2.

توجد في مجلد `fonts/`، وتراخيصها في `fonts/licenses/`.

## الأداة المرفقة
```bash
python3 <مسار المهارة>/scripts/font_tool.py list                         # قائمة الخطوط واستخداماتها
python3 <مسار المهارة>/scripts/font_tool.py specimen fonts.pdf --text "نص العميل"   # عينة PDF للمقارنة
python3 <مسار المهارة>/scripts/font_tool.py webkit site --only "Cairo,Tajawal"      # خطوط + fonts.css لموقع
python3 <مسار المهارة>/scripts/font_tool.py install --only "Amiri"                  # تثبيت هنا لرسوم matplotlib وPDF
```

## سير العمل
1. **حدد السياق:** واجهة رقمية، أو نص طويل للقراءة، أو مطبوع، أو عنوان أو شعار، أو محتوى أطفال، أو مستند رسمي.
2. **اختر خطين كحد أقصى** من `references/font-guide.md`: خط للعناوين بشخصية، وخط للنص مقروء.
3. **اعرض عينة** للمستخدم عند المفاضلة (`specimen`) بنصه هو، لا بنص عام.
4. **ضمّن الخط بالطريقة الصحيحة** حسب الوجهة، كما في `references/embedding.md`.
5. **تحقق بصريًا:** اتصال الحروف، وعدم ظهور مربعات فارغة، والتشكيل، والأرقام، والاتجاه.

## قواعد سريعة
- العربية: ارتفاع السطر من 1.7 إلى 1.9، ولا `letter-spacing`، ولا مائل مصطنع، وحجم أكبر بنحو 5 إلى 10% من اللاتيني.
- لا تزد عن 4 أوزان في المشروع.
- الأرقام في الجداول والأسعار متساوية العرض (`tabular-nums`).
- لا تستخدم خطًا تجاريًا مدفوعًا دون ترخيص. إن طلبه المستخدم فنبّه على الترخيص، واقترح بديلًا مجانيًا قريبًا منه.
- لا تقلّد خطوط العلامات التجارية المحمية في الشعارات.
