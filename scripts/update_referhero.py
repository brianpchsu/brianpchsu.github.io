#!/usr/bin/env python3
"""Fetch ReferHero Sheet CSV (URL from env REFERHERO_CSV_URL) and write referhero/data.json.
The CSV URL must never be committed; it lives in GitHub Actions secrets."""
import csv, io, json, os, sys, urllib.request, datetime

url = os.environ.get("REFERHERO_CSV_URL", "").strip()
if not url:
    print("REFERHERO_CSV_URL not set", file=sys.stderr); sys.exit(1)
with urllib.request.urlopen(url, timeout=60) as r:
    text = r.read().decode("utf-8-sig")
rows = list(csv.reader(io.StringIO(text)))
if len(rows) < 3:
    print("CSV too short", file=sys.stderr); sys.exit(1)
keys = ["timestamp", "company", "contact", "maxJobs", "requirements", "location", "notes", "hiring"]
records = []
for row in rows[2:]:
    if not any(c.strip() for c in row):
        continue
    rec = {k: (row[i].strip() if i < len(row) and row[i].strip() else "-") for i, k in enumerate(keys)}
    records.append(rec)
try:
    with open("referhero/data.json", encoding="utf-8") as f:
        old = json.load(f)
    if old.get("records") == records:
        print("no change, skip write")
        sys.exit(0)
except (FileNotFoundError, json.JSONDecodeError):
    pass
out = {"updated_at": datetime.datetime.now(datetime.timezone.utc).isoformat(), "count": len(records), "records": records}
with open("referhero/data.json", "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print(f"wrote {len(records)} records")
