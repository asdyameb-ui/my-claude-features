# الطباعة العربية في الواجهات

## أزواج خطوط مجربة (مجانية من Google Fonts)
| العناوين | النص | الإحساس |
|---|---|---|
| Readex Pro | IBM Plex Sans Arabic | حديث تقني متوازن |
| Reem Kufi | Tajawal | هندسي تراثي معاصر |
| Amiri | IBM Plex Sans Arabic | فاخر تحريري |
| Cairo (800) | Cairo (400) | جريء شبابي |
| Almarai (800) | Almarai (400) | نظيف ودود |
| Baloo Bhaijaan 2 | Tajawal | طفولي مرح |
| Aref Ruqaa | Noto Naskh Arabic | تراثي احتفالي، وللعناوين القصيرة فقط |
| Markazi Text | Tajawal | دافئ أدبي |

## قواعد ذهبية
- ارتفاع السطر: 1.7 إلى 1.9 للنص العربي، و1.2 إلى 1.35 للعناوين الكبيرة.
- لا تستخدم `letter-spacing` مع العربية، فهو يقطع اتصال الحروف.
- لا تستخدم `text-transform` ولا الخط المائل المصطنع مع العربية.
- طول السطر من 45 إلى 75 حرفًا: `max-width: 68ch`.
- اجعل النص العربي أكبر بنحو 5 إلى 10% من المقابل اللاتيني، لأن العين العربية تحتاجه.
- عند خلط العربية بالإنجليزية اختر خطين متقاربين في الارتفاع، أو استخدم `size-adjust` في `@font-face`.
- الأرقام: استخدم الأرقام الهندية (٠١٢٣) في المحتوى الأدبي والرسمي، والأرقام العربية الغربية (0123) في البيانات والجداول والأسعار، مع `font-variant-numeric: tabular-nums` في الجداول.
- علامات الترقيم العربية: الفاصلة (،) والفاصلة المنقوطة (؛) وعلامة الاستفهام (؟).

## RTL صحيح
```html
<html lang="ar" dir="rtl">
```
- استخدم الخصائص المنطقية: `margin-inline-start` و`padding-inline-end` و`inset-inline-start` و`border-start-start-radius`.
- اعكس أيقونات الاتجاه فقط (الأسهم، والرجوع، والتالي)، ولا تعكس الشعارات والساعات وعلامة الصح.
- في المدخلات التي تقبل الإنجليزية (البريد والروابط) استخدم `dir="ltr"` على الحقل نفسه.
- شريط التقدم والمؤشرات تبدأ من اليمين.

## تحميل الخطوط بكفاءة
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600&family=Readex+Pro:wght@600;800&display=swap" rel="stylesheet">
```
حدّد الأوزان التي تحتاجها فقط، ولا تزد عن أربعة أوزان في الصفحة.
