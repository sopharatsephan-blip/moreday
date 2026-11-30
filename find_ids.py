import re
import json

with open('gdrive_source.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Let's search around the filename strings in text
target_names = [
    "2kw product",
    "2kw function",
    "2kw product detail",
    "2kw product infographic",
    "260109 Moreday",
    "battery.pdf",
    "energy storage battery.pdf",
    "moreday catalog",
    "MDS-512100",
    "MD-BXS500"
]

file_info = {}

for name in target_names:
    pos = 0
    while True:
        idx = text.find(name, pos)
        if idx == -1:
            break
        # grab surrounding 500 chars
        snippet = text[max(0, idx - 400): min(len(text), idx + 400)]
        # find google drive ID pattern (28-44 chars of alphanumeric, _ or -)
        ids = re.findall(r'([a-zA-Z0-9_-]{28,45})', snippet)
        print(f"Found '{name}' at {idx}:")
        print("Surrounding snippet:", snippet[:200])
        print("Possible IDs:", ids)
        print("="*40)
        pos = idx + len(name)

