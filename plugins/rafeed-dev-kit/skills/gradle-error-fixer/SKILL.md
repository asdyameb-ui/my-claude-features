---
name: gradle-error-fixer
description: "إصلاح أخطاء Gradle في بناء Android في مشروع رفيد (البند 22)."
---

# إصلاح أخطاء Gradle في بناء Android

1. اقرأ رسالة الخطأ كاملة وحدد نوعها: إصدار Java/AGP/Kotlin، أو SDK مفقود، أو تعارض اعتماديات، أو ذاكرة.
2. تحقق: `flutter doctor -v`، و`android/gradle/wrapper/gradle-wrapper.properties`، و`android/settings.gradle`، وإصدار Java (`java -version`).
3. طبّق إصلاحًا واحدًا في كل مرة، ثم `flutter clean && flutter pub get && flutter build apk --debug`.
4. للذاكرة: `org.gradle.jvmargs=-Xmx4g` في `android/gradle.properties`.
5. سجّل الإصلاح الناجح في `docs/DECISIONS.md`.

## قواعد ثابتة
- **سلامة طبية:** لا تقترح أي جرعة دواء ولا تحسبها. حالات الطوارئ (سكر الدم أقل من 54 أو أكثر من 400 mg/dL) تعرض فورًا توجيه الطوارئ وتتجاوز أي رد من الذكاء الاصطناعي. وكل معلومة طبية بمصدر، وإلا «لا أعرف».
- مهمة واحدة ثم تقرير: ما يعمل، وما لم يُختبر.
- commit محلي فقط، ولا push.
