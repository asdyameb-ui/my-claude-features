---
name: unlearning-methods-explainer
description: "شرح وتحليل طرق Machine Unlearning في LLMs (gradient ascent, gradient difference, KL, NPO, SimNPO, RMU, task arithmetic, SISA, SCRUB, ICUL). استخدمها عند السؤال عن طريقة أو مقارنة طرق."
---

# unlearning-methods-explainer

شرح وتحليل طرق Machine Unlearning في LLMs (gradient ascent, gradient difference, KL, NPO, SimNPO, RMU, task arithmetic, SISA, SCRUB, ICUL). استخدمها عند السؤال عن طريقة أو مقارنة طرق.

## الخطوات

1. اشرح فكرة الطريقة بلغة بسيطة ثم بصيغة رياضية (دالة الخسارة على forget set و retain set).
2. وضّح هل هي exact أم approximate، وهل تحتاج إعادة تدريب أو وصولًا للأوزان.
3. اذكر الميزات والعيوب: الانهيار (model collapse)، فقدان المنفعة (utility)، قابلية الاسترجاع (relearning).
4. قارن الطرق في جدول: التكلفة، جودة النسيان، الحفاظ على المنفعة، المقاومة للهجمات.
5. أعط مثالًا بسيطًا بكود PyTorch/Hugging Face عند الطلب.

## قواعد عامة

- أجب بلغة المستخدم (العربية افتراضيًا).
- لا تخترع مصادر أو أرقامًا؛ ابحث وتحقّق عند الحاجة لمعلومة حديثة.
- اسأل سؤالًا واحدًا فقط إن كانت معلومة أساسية ناقصة، وإلا ابدأ مباشرة.

## ملاحظات

- اربط كل طريقة بورقتها الأصلية مع رابط إن أمكن.
