import re
import json

with open('gdrive_source.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Look for filenames
patterns = [
    r'([a-zA-Z0-9_\-\s\(\)\.]+\.(?:jpg|jpeg|png|webp|pdf|docx|xlsx))',
    r'\"([a-zA-Z0-9_\-\s\(\)\.]+\.(?:jpg|jpeg|png|webp|pdf))\"'
]

found = set()
for p in patterns:
    for m in re.findall(p, text, re.IGNORECASE):
        found.add(m)

print(f"Total filenames found: {len(found)}")
for item in sorted(found):
    print("-", item)

# Search for Google Drive item JSON data
# Usually `_drive_` or `window['_DRIVE_` or `[\"item_id\"`
items = re.findall(r'\[\"([a-zA-Z0-9_-]{28,40})\",\[\"([^\"]+)\"', text)
print(f"Item matches: {len(items)}")
for it in items[:25]:
    print(it)

