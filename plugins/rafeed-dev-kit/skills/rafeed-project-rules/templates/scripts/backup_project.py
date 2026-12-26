#!/usr/bin/env python3
"""Daily project backup (item 100): zips the project (without build caches) into a dated archive.
Usage: python3 backup_project.py PROJECT_DIR BACKUP_DIR [--keep 14]"""
import argparse, datetime, os, zipfile
SKIP = {".dart_tool", "build", ".gradle", ".idea", "node_modules", ".git"}
ap = argparse.ArgumentParser(); ap.add_argument("project"); ap.add_argument("dest"); ap.add_argument("--keep", type=int, default=14)
a = ap.parse_args(); os.makedirs(a.dest, exist_ok=True)
name = os.path.join(a.dest, f"rafeed-{datetime.date.today():%Y-%m-%d}.zip")
with zipfile.ZipFile(name, "w", zipfile.ZIP_DEFLATED) as z:
    for root, dirs, files in os.walk(a.project):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for f in files:
            p = os.path.join(root, f); z.write(p, os.path.relpath(p, a.project))
old = sorted(f for f in os.listdir(a.dest) if f.startswith("rafeed-") and f.endswith(".zip"))
for f in old[:-a.keep]:
    os.remove(os.path.join(a.dest, f))
print("backup:", name)
