---
name: storybook-image-prompts
description: "أوامر توليد صور متسقة لكتاب أطفال لأدوات مثل ChatGPT Images و Midjourney و Gemini و Firefly، مع شخصية ثابتة من صورة مرجعية وبدون نص داخل الصور (consistent character image prompts, storybook illustration prompts). استخدمها عند رسم القصة بأداة صور خارجية."
---

# أوامر الصور المتسقة للقصة

## بنية كل أمر (بالإنجليزية)
```
[STYLE] Soft children's picture-book illustration, warm pastel palette, gentle lighting, rounded shapes, clean background, no text, no letters, no words.
[CHARACTER] <سطر الهوية من بطاقة الشخصية حرفيًا>
[SCENE] <من المخطط: المكان + ما يحدث + التعبير + العناصر الإلزامية>
[CAMERA] <wide / medium / close-up>, eye level, portrait 4:3 crop.
[NEGATIVE] no text, no watermark, no extra fingers, no distorted face, modest clothing.
```

## قواعد الثبات
1. ابدأ بتوليد **ورقة الشخصية** (character sheet): البطل من الأمام والجانب بثلاثة تعابير، واستخدمها مرجعًا لكل الصفحات. في الأدوات التي تدعم الصورة المرجعية أو ميزة الشخصية الثابتة، ارفعها مع كل أمر.
2. ألصق سطر الهوية **حرفيًا** في كل أمر، ولا تختصره.
3. ثبّت الأسلوب وكلمات الإضاءة والألوان في كل الأوامر.
4. اطلب نسبة 4:3 أفقية للصفحات، و3:4 عمودية للغلاف.

## الخصوصية
الأفضل عدم رفع صورة الطفل الحقيقية لأداة خارجية، والاكتفاء بالوصف أو بورقة الشخصية الكرتونية. القرار لولي الأمر، فاذكر ذلك له مرة واحدة.

## التسليم والاستلام
- قدّم جدولًا: رقم الصفحة، والأمر، واسم الملف المطلوب (p01.png إلى pNN.png).
- عند رفع المستخدم للصور: تحقق من كل صورة مقابل العناصر الإلزامية وثبات البطل. إن وُجد نص داخل صورة فاطلب إعادة توليدها، أو قصّ الجزء، أو غطِّه.
