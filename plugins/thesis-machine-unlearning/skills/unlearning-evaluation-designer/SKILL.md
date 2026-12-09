---
name: unlearning-evaluation-designer
description: "تصميم تقييم Machine Unlearning: المعايير TOFU و WMDP و MUSE و RWKU والمقاييس forget quality و model utility و MIA و truth ratio و ROUGE. استخدمها عند تخطيط أو تحليل تقييم."
---

# unlearning-evaluation-designer

تصميم تقييم Machine Unlearning: المعايير TOFU و WMDP و MUSE و RWKU والمقاييس forget quality و model utility و MIA و truth ratio و ROUGE. استخدمها عند تخطيط أو تحليل تقييم.

## الخطوات

1. حدد ما يجب نسيانه (forget set) وما يجب الحفاظ عليه (retain set).
2. اختر المعيار المناسب: TOFU للمؤلفين الوهميين، WMDP للمعرفة الخطرة، MUSE للكتب والأخبار، RWKU للمعرفة الحقيقية.
3. اختر المقاييس: جودة النسيان، منفعة النموذج، هجمات العضوية (MIA)، مقاومة إعادة التعلم، والأداء على معايير عامة (MMLU).
4. اقترح خطوط أساس (baselines): النموذج الأصلي، النموذج المعاد تدريبه بدون البيانات (retrain oracle)، وطرق منشورة.
5. أخرج جدول تصميم التجربة وخطة تحليل إحصائي.

## قواعد عامة

- أجب بلغة المستخدم (العربية افتراضيًا).
- لا تخترع مصادر أو أرقامًا؛ ابحث وتحقّق عند الحاجة لمعلومة حديثة.
- اسأل سؤالًا واحدًا فقط إن كانت معلومة أساسية ناقصة، وإلا ابدأ مباشرة.
