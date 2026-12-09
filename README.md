# my-claude-features

**100 ميزة (مهارة) لـ Claude** في 10 مجموعات، بالعربية.

| # | المجموعة | المجلد |
|---|---|---|
| 1 | رسالة الماجستير: Machine Unlearning في LLMs | `plugins/thesis-machine-unlearning` |
| 2 | سير العمل البحثي في Claude | `plugins/research-workflow` |
| 3 | البرمجة | `plugins/programming` |
| 4 | الجرافكس والتصميم | `plugins/graphics-design` |
| 5 | الوظائف في السعودية | `plugins/saudi-jobs` |
| 6 | تحليل البيانات | `plugins/data-analysis` |
| 7 | الإنتاجية والتخطيط | `plugins/productivity` |
| 8 | اللغة العربية والترجمة | `plugins/arabic-language` |
| 9 | الأعمال والتسويق | `plugins/business-marketing` |
| 10 | التعليم والتعلم | `plugins/learning-education` |

القائمة الكاملة في [FEATURES.md](FEATURES.md).

## ملفات مهمة

- [docs/plan-guide.md](docs/plan-guide.md): الخطة المدفوعة المناسبة للرسالة، وكيف تفعّل كل ميزة.
- [docs/thesis-project-instructions.md](docs/thesis-project-instructions.md): تعليمات جاهزة لمشروع الرسالة في Claude.

## التثبيت

**في claude.ai:** Plugins ← Add marketplace (أو Add from GitHub) ← اكتب:

```
asdyameb-ui/my-claude-features
```

ثم ثبّت المجموعات التي تريدها.

**في Claude Code:**

```
/plugin marketplace add asdyameb-ui/my-claude-features
/plugin install thesis-machine-unlearning@my-claude-features
```

## البنية

```
.claude-plugin/marketplace.json      ← يجمع المجموعات العشر
plugins/<group>/.claude-plugin/plugin.json
plugins/<group>/skills/<skill>/SKILL.md   ← كل ميزة
```

لإضافة ميزة جديدة: أنشئ مجلدًا داخل `skills/` فيه `SKILL.md` بنفس الشكل.
