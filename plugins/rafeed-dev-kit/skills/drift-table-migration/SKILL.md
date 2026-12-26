---
name: drift-table-migration
description: "إضافة جدول drift مع migration في مشروع رفيد (البند 25)."
---

# إضافة جدول drift مع migration

1. عرّف الجدول في `lib/data/tables/`.
2. أضفه إلى `@DriftDatabase(tables: [...])` وارفع `schemaVersion` بواحد.
3. اكتب `MigrationStrategy` مع `onUpgrade` يضيف الجدول للإصدار الجديد فقط (`if (from < N) await m.createTable(...)`).
4. شغّل `dart run build_runner build --delete-conflicting-outputs`.
5. اختبر الترقية من الإصدار السابق ببيانات موجودة، ولا تحذف بيانات المستخدم.

## قواعد ثابتة
- **سلامة طبية:** لا تقترح أي جرعة دواء ولا تحسبها. حالات الطوارئ (سكر الدم أقل من 54 أو أكثر من 400 mg/dL) تعرض فورًا توجيه الطوارئ وتتجاوز أي رد من الذكاء الاصطناعي. وكل معلومة طبية بمصدر، وإلا «لا أعرف».
- مهمة واحدة ثم تقرير: ما يعمل، وما لم يُختبر.
- commit محلي فقط، ولا push.
