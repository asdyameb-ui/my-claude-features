# تضمين الخطوط حسب الوجهة

## مواقع وصفحات HTML
- **من Google Fonts (الأسهل):**
```html
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;700&family=Tajawal:wght@400;700&display=swap" rel="stylesheet">
```
- **محليًا (يعمل دون اتصال، ومناسب للخصوصية):** استخدم `font_tool.py webkit` لإنشاء مجلد `fonts/` وملف `fonts.css`، ثم أضف `<link rel="stylesheet" href="fonts.css">`.
- أضف دائمًا خطًا احتياطيًا: `font-family: 'Cairo', 'Tajawal', system-ui, sans-serif;`.
- استخدم `font-display: swap` لتجنب اختفاء النص أثناء التحميل.

## ملفات PDF
- **WeasyPrint:** `@font-face` بمسار `file://` إلى ملف الخط، وهو يتولى تشكيل العربية واتجاهها تلقائيًا.
- **ReportLab:** لا يشكّل العربية وحده، فيحتاج arabic-reshaper وpython-bidi. الأفضل استخدام WeasyPrint.
- تأكد بعد الإنشاء من ظهور الخط داخل الملف: `pdffonts file.pdf`.

## Word (.docx)
- الخط يجب أن يكون مثبتًا على جهاز من يفتح الملف، وإلا استُبدل بخط آخر.
- للخطوط المضمّنة اقترح على المستخدم: Word ثم ملف، ثم خيارات، ثم حفظ، ثم تضمين الخطوط في الملف (في ويندوز).
- الخيار الآمن للمستندات المشتركة: خطوط موجودة في Office مثل Arial وTahoma وSakkal Majalla وTraditional Arabic، أو تصدير نسخة PDF.
- في python-docx اضبط خط النص المعقد (cs) للعربية، لا خط ascii فقط.

## العروض (PowerPoint وGoogle Slides)
- Google Slides يتيح كثيرًا من خطوط Google العربية مباشرة، مثل Cairo وTajawal وAmiri وAlmarai.
- PowerPoint: ثبّت الخط أو ضمّنه عند الحفظ، أو صدّر PDF للعرض الآمن.

## الصور والرسوم (matplotlib وPillow)
- matplotlib لا يشكّل العربية، فيحتاج `arabic_reshaper` + `bidi.algorithm.get_display` قبل رسم النص، مع خط عربي مثبت (`font_tool.py install`).
- Pillow: استخدم `ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)` إن توفر libraqm، وإلا فأعد التشكيل يدويًا.
- البديل الأسهل: ارسم النص العربي في HTML وحوّله إلى صورة بالمتصفح (Playwright).

## حل المشكلات الشائعة
| المشكلة | السبب | الحل |
|---|---|---|
| مربعات بدل الحروف | الخط لا يحتوي العربية أو غير محمّل | ضع خطًا عربيًا أولًا في `font-family` |
| حروف منفصلة أو معكوسة | الأداة لا تشكّل العربية | استخدم متصفحًا أو WeasyPrint، أو reshaper مع bidi |
| تشكيل متداخل أو مقطوع | ارتفاع السطر صغير | ارفع `line-height` إلى 1.8 أو أكثر |
| أرقام بالشكل غير المطلوب | إعدادات اللغة | `font-variant-numeric` أو تحويل الأرقام في النص |
| الخط مختلف عند العميل | غير مثبت أو غير مضمّن | ضمّنه أو صدّر PDF |

## الترخيص
- خطوط OFL المضمّنة: مسموح بها تجاريًا، وفي التضمين والتعديل. لا يُباع الخط وحده، وإذا عُدّل الخط يجب تغيير اسمه.
- خطوط النظام (مثل Sakkal Majalla): مرخصة للاستخدام على الجهاز، وتضمينها في المواقع غير مسموح غالبًا.
- الخطوط التجارية (مثل خطوط 29LT وBahij): تحتاج شراء ترخيص للويب أو التطبيق أو الطباعة كلٌّ على حدة.
