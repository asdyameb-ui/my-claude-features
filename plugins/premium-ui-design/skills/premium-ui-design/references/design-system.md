# بناء نظام التصميم (Design Tokens)

انسخ هذا الهيكل وعدّل القيم حسب الاتجاه المختار.

```css
:root {
  /* الألوان */
  --bg: #F6EFE6;            /* الخلفية */
  --surface: #FFFDF9;       /* البطاقات */
  --ink: #2B2420;           /* النص الرئيسي */
  --ink-soft: #6B5E55;      /* النص الثانوي: مشتق من النص لا رمادي عام */
  --line: color-mix(in oklab, var(--ink) 12%, transparent);
  --primary: #B5532E;
  --primary-ink: #FFFFFF;   /* النص فوق اللون الأساسي */
  --accent: #1F6F6B;        /* لون تمييز واحد فقط */
  --success: #2E7D4F; --warning: #B7791F; --danger: #B42318;

  /* الخطوط */
  --font-display: "Readex Pro", system-ui, sans-serif;
  --font-body: "IBM Plex Sans Arabic", system-ui, sans-serif;
  --step--1: clamp(.83rem, .8rem + .15vw, .9rem);
  --step-0:  clamp(1rem, .96rem + .2vw, 1.1rem);
  --step-1:  clamp(1.25rem, 1.15rem + .5vw, 1.45rem);
  --step-2:  clamp(1.56rem, 1.38rem + .9vw, 1.95rem);
  --step-3:  clamp(1.95rem, 1.6rem + 1.7vw, 2.8rem);
  --step-4:  clamp(2.44rem, 1.8rem + 3.2vw, 4.2rem);

  /* المسافات (شبكة 4px) */
  --s-1: 4px; --s-2: 8px; --s-3: 12px; --s-4: 16px; --s-5: 24px;
  --s-6: 32px; --s-7: 48px; --s-8: 64px; --s-9: 96px;

  /* الشكل */
  --radius: 14px;
  --shadow-1: 0 1px 2px color-mix(in oklab, var(--ink) 8%, transparent),
              0 4px 12px color-mix(in oklab, var(--primary) 8%, transparent);
  --shadow-2: 0 2px 4px color-mix(in oklab, var(--ink) 6%, transparent),
              0 16px 40px color-mix(in oklab, var(--primary) 14%, transparent);

  /* الحركة */
  --ease: cubic-bezier(.2, .8, .2, 1);
  --t-fast: 150ms; --t: 240ms; --t-slow: 400ms;
}
@media (prefers-color-scheme: dark) { /* اعكس --bg و--surface و--ink وخفف التشبع */ }
@media (prefers-reduced-motion: reduce) { * { animation: none !important; transition: none !important; } }
```

## قواعد اشتقاق الألوان
1. اختر اللون الأساسي من مزاج المشروع، لا من العادة.
2. اشتق المحايدات بمزج 2 إلى 6% من اللون الأساسي مع الأبيض أو الأسود.
3. لون تمييز واحد فقط، وتستخدمه في أقل من 10% من المساحة: الأزرار الرئيسية والإشعارات.
4. تحقق من التباين: النص العادي 4.5:1 على الأقل، والنص الكبير 3:1.

## سلم الأحجام
- العنوان البطل `--step-4`، وعناوين الأقسام `--step-3`، وعناوين البطاقات `--step-1`، والنص `--step-0`.
- لا تستخدم أكثر من 5 أحجام في الشاشة الواحدة.

## المكونات الأساسية التي تُصمم أولًا
زر (أساسي، ثانوي، شبحي)، حقل إدخال، بطاقة، شارة، تبويبات، جدول، رسالة فارغة، مؤشر تحميل (skeleton)، وتنبيه. صمم الحالات الست لكل منها: عادي، hover، focus، active، معطّل، وتحميل.
