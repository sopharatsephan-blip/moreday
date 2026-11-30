import re

with open('gdrive_source.html', 'r', encoding='utf-8') as f:
    text = f.read()

# Pattern for data-id="<ID>" ... followed by title or text
# or ssk='6:by9fbe38:<ID>-0-16' data-id="<ID>" ...
matches = re.findall(r'data-id="([a-zA-Z0-9_-]{28,40})"[^>]*>.*?aria-label="([^"]+)"', text, re.DOTALL)
print(f"Matched aria-labels: {len(matches)}")
for file_id, label in matches:
    print(f"{file_id} -> {label}")

# Also check data-id with subsequent span or text
cards = re.findall(r'data-id="([a-zA-Z0-9_-]{28,40})".*?([a-zA-Z0-9_\-\s\(\)\.]+\.(?:jpg|jpeg|png|webp|pdf))', text, re.DOTALL)
print(f"Matched cards: {len(cards)}")
seen = set()
for file_id, filename in cards:
    if file_id not in seen:
        seen.add(file_id)
        print(f"{file_id} : {filename.strip()}")

