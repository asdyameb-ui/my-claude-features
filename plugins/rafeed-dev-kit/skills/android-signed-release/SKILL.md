---
name: android-signed-release
description: "تجهيز نسخة Android موقّعة في مشروع رفيد (البند 39)."
---

# تجهيز نسخة Android موقّعة

1. أنشئ مفتاح التوقيع بنفسك (المستخدم يُدخل كلمة السر في الطرفية، لا في المحادثة): `keytool -genkey -v -keystore ~/rafeed.jks -keyalg RSA -keysize 2048 -validity 10000 -alias rafeed`.
2. `android/key.properties` خارج git (أضفه إلى .gitignore).
3. اضبط `signingConfigs` في `android/app/build.gradle`.
4. `flutter build appbundle --release` أو `apk --release`.
5. احتفظ بنسخة احتياطية آمنة للمفتاح؛ فقدانه يمنع التحديثات.

## قواعد ثابتة
- **سلامة طبية:** لا تقترح أي جرعة دواء ولا تحسبها. حالات الطوارئ (سكر الدم أقل من 54 أو أكثر من 400 mg/dL) تعرض فورًا توجيه الطوارئ وتتجاوز أي رد من الذكاء الاصطناعي. وكل معلومة طبية بمصدر، وإلا «لا أعرف».
- مهمة واحدة ثم تقرير: ما يعمل، وما لم يُختبر.
- commit محلي فقط، ولا push.
