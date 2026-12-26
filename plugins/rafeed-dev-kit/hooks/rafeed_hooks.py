#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Rafeed project hooks (items 46-60). Active ONLY inside the Rafeed project:
pubspec.yaml whose name contains 'rafeed', or CLAUDE.md mentioning 'رفيد', or RAFEED_HOOKS=1.
Modes: pre-bash | pre-edit | post-edit | stop   (input: hook JSON on stdin)"""
import json, os, re, shutil, socket, subprocess, sys, time, urllib.request

MODE = sys.argv[1] if len(sys.argv) > 1 else ""
try:
    DATA = json.load(sys.stdin)
except Exception:
    DATA = {}
CWD = DATA.get("cwd") or os.environ.get("CLAUDE_PROJECT_DIR") or os.getcwd()
TI = DATA.get("tool_input") or {}

KEY_FILES = re.compile(r"(^|[\\/])(\.env(\..*)?|key\.properties|google-services\.json|GoogleService-Info\.plist)$|\.(jks|keystore|pem|p12|pfx)$", re.I)
DOWNLOADS = re.compile(r"\b(flutter\s+pub\s+(get|upgrade|add)|dart\s+pub\s+(get|upgrade|add)|pip3?\s+install|npm\s+(i|install)|curl\s|wget\s|git\s+clone|huggingface-cli\s+download|kaggle\s+\w+\s+download)\b")
DOSE = re.compile(r"(\d+(\.\d+)?\s*(units?|IU|mg|mcg|ml|mL|وحدة|وحدات|ملغ|مجم|ملي|مل)\b)|((dose|dosage|جرعة|الجرعة)\s*[:=]?\s*\d)", re.I)
UI_TEXT = re.compile(r"""\bText\(\s*(['"])(.*?)\1""")


def active():
    if os.environ.get("RAFEED_HOOKS") == "1":
        return True
    try:
        if re.search(r"^name:\s*.*rafeed", open(os.path.join(CWD, "pubspec.yaml"), encoding="utf-8").read(), re.M | re.I):
            return True
    except OSError:
        pass
    try:
        return "رفيد" in open(os.path.join(CWD, "CLAUDE.md"), encoding="utf-8").read()
    except OSError:
        return False


def deny(msg):            # blocks the tool call; message goes to Claude
    print(msg, file=sys.stderr); sys.exit(2)


def ask(msg):             # asks the user to confirm
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": "ask",
                                             "permissionDecisionReason": msg}}, ensure_ascii=False)); sys.exit(0)


def feedback(msg, block=False):  # PostToolUse: tell Claude
    out = {"decision": "block", "reason": msg} if block else \
          {"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": msg}}
    print(json.dumps(out, ensure_ascii=False)); sys.exit(0)


def run(cmd, timeout=90):
    try:
        p = subprocess.run(cmd, cwd=CWD, capture_output=True, text=True, timeout=timeout, shell=isinstance(cmd, str))
        return p.returncode, (p.stdout + p.stderr).strip()
    except (FileNotFoundError, subprocess.TimeoutExpired) as e:
        return None, str(e)


def dir_stats(path, limit=5000):
    n = size = 0
    for root, _, files in os.walk(path):
        for f in files:
            n += 1
            try: size += os.path.getsize(os.path.join(root, f))
            except OSError: pass
            if n > limit: return n, size
    return n, size


if not active():
    sys.exit(0)

# ======================= PreToolUse: Bash =======================
if MODE == "pre-bash":
    cmd = TI.get("command", "")
    # 53: log every command
    try:
        os.makedirs(os.path.join(CWD, ".claude"), exist_ok=True)
        with open(os.path.join(CWD, ".claude", "rafeed-command-log.txt"), "a", encoding="utf-8") as f:
            f.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')}\t{cmd}\n")
    except OSError:
        pass
    # 49: no push / no remote changes
    if re.search(r"\bgit\s+push\b", cmd) or re.search(r"\bgit\s+remote\s+(add|set-url|rename)\b", cmd):
        deny("ممنوع git push وتعديل remote في مشروع رفيد (القاعدة 3). احفظ commit محليًا فقط.")
    # 50: no deleting big folders
    m = re.search(r"(rm\s+-[a-zA-Z]*r[a-zA-Z]*f?|rm\s+-[a-zA-Z]*f[a-zA-Z]*r|Remove-Item\b.*-Recurse|rmdir\s+/s|rd\s+/s)\s+(.+)", cmd, re.I)
    if m:
        for target in re.findall(r"""['"]?([^\s'"]+)['"]?""", m.group(2)):
            if target.startswith("-"):
                continue
            p = os.path.join(CWD, os.path.expanduser(target))
            if os.path.isdir(p):
                n, size = dir_stats(p)
                if n > 200 or size > 100 * 1024 * 1024 or os.path.abspath(p) in (os.path.abspath(CWD), os.path.expanduser("~")):
                    deny(f"ممنوع حذف مجلد كبير ({target}: {n} ملف، {size // (1024*1024)}MB). انقله إلى _to_delete واطلب موافقة المستخدم.")
    if DOWNLOADS.search(cmd):
        # 54: free disk space
        free = shutil.disk_usage(CWD).free
        if free < 2 * 1024 ** 3:
            deny(f"المساحة الحرة {free // (1024**2)}MB أقل من 2GB. نظّف المساحة قبل التنزيل (مثل flutter clean).")
        # 55: internet check
        ok = False
        for host in ("pub.dev", "github.com", "1.1.1.1"):
            try:
                socket.create_connection((host, 443), timeout=3).close(); ok = True; break
            except OSError:
                continue
        if not ok:
            deny("لا يوجد اتصال بالإنترنت. تحقق من الشبكة، أو استخدم مرآة pub الاحتياطية (البند 99): PUB_HOSTED_URL=https://pub.flutter-io.cn")
    # 56: affected tests before commit
    if re.search(r"\bgit\s+commit\b", cmd):
        code, out = run(["git", "diff", "--cached", "--name-only"])
        changed = [l for l in (out or "").splitlines() if l.startswith("lib/") and l.endswith(".dart")]
        tests = [("test/" + c[4:]).replace(".dart", "_test.dart") for c in changed]
        tests = [t for t in tests if os.path.exists(os.path.join(CWD, t))]
        if tests:
            code, out = run(["flutter", "test", *tests], timeout=110)
            if code not in (0, None):
                deny("فشلت الاختبارات المتأثرة، فلم يتم الحفظ:\n" + out[-1500:])
    sys.exit(0)

# ======================= PreToolUse: Edit/Write =======================
if MODE == "pre-edit":
    path = TI.get("file_path", "") or TI.get("path", "")
    rel = os.path.relpath(path, CWD) if path else ""
    # 48: key files
    if KEY_FILES.search(path):
        deny(f"ممنوع تعديل ملفات المفاتيح والأسرار ({rel}). يعدّلها المستخدم بنفسه.")
    text = TI.get("content") or TI.get("new_string") or "".join(e.get("new_string", "") for e in TI.get("edits", []) or [])
    if path.endswith(".dart") and rel.replace("\\", "/").startswith("lib/"):
        # 57: no English UI text
        eng = [s for _, s in UI_TEXT.findall(text) if re.search(r"[A-Za-z]{3,}.*\s+[A-Za-z]{2,}", s) and not re.search(r"[\u0600-\u06FF]", s)]
        if eng:
            deny("ممنوع نص إنجليزي في واجهة رفيد: " + "، ".join(eng[:5]) + ". اكتبه بالعربية أو ضعه في ملف الترجمة.")
        # 51: dose warning
        if DOSE.search(text):
            ask("تنبيه أمان طبي: التعديل يحتوي ما يشبه رقم جرعة (" + DOSE.search(text).group(0) + "). ممنوع اقتراح الجرعات أو حسابها. هل تؤكد أن هذا ليس جرعة؟")
    sys.exit(0)

# ======================= PostToolUse: Edit/Write =======================
if MODE == "post-edit":
    path = TI.get("file_path", "") or TI.get("path", "")
    rel = (os.path.relpath(path, CWD) if path else "").replace("\\", "/")
    notes = []
    if path.endswith(".dart") and os.path.exists(path):
        # 46: format
        run(["dart", "format", path], timeout=60)
        # 47: analyze
        code, out = run(["dart", "analyze", path], timeout=90)
        if code not in (0, None) and re.search(r"\berror\b", out):
            feedback("نتيجة dart analyze فيها أخطاء، أصلحها:\n" + out[-1500:], block=True)
    # 58: knowledge/reference reminder
    if re.search(r"(^|/)(assets/reference|knowledge|lib/knowledge|assets/kb)/", rel):
        notes.append("عدّلت ملف معرفة: حدّث المرجع وفهرسه، وتأكد أن لكل فقرة مصدرًا (البند 28).")
    # 59: asset size
    if rel.startswith("assets/") and os.path.exists(path) and os.path.getsize(path) > 1024 * 1024:
        notes.append(f"حجم الأصل {rel} = {os.path.getsize(path) // 1024}KB (أكبر من 1MB). اضغطه (WebP للصور، وopus أو mp3 منخفض للصوت).")
    if notes:
        feedback(" ".join(notes))
    sys.exit(0)

# ======================= Stop =======================
if MODE == "stop":
    if DATA.get("stop_hook_active"):
        sys.exit(0)
    # 52: local auto-commit at end of session
    code, out = run(["git", "status", "--porcelain"])
    if code == 0 and out:
        run(["git", "add", "-A"])
        run(["git", "reset", "-q", "--", ".claude/rafeed-command-log.txt"])  # keep the log out of commits
        staged_code, staged = run(["git", "diff", "--cached", "--name-only"])
        if not any(KEY_FILES.search(f) for f in (staged or "").splitlines()):
            run(["git", "commit", "-m", f"auto: حفظ نهاية الجلسة {time.strftime('%Y-%m-%d %H:%M')}"])
        else:
            run(["git", "reset"])
    # 60: phone notification (set RAFEED_NTFY_TOPIC and install the ntfy app on the phone)
    topic = os.environ.get("RAFEED_NTFY_TOPIC")
    if topic:
        try:
            urllib.request.urlopen(urllib.request.Request(f"https://ntfy.sh/{topic}", data="انتهت مهمة Claude في رفيد".encode("utf-8"),
                                                          headers={"Title": "Rafeed"}), timeout=5)
        except Exception:
            pass
    sys.exit(0)
