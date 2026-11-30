import urllib.request
import os

downloads = [
    ("117z_awLOXb0yoPCmD5m42Lws4NG9oKME", "docs/quotation.pdf"),
    ("19S2HXTaIQA20yQesq7Hcy3a7zR-MqU8y", "docs/PI.pdf")
]

for file_id, path in downloads:
    full_path = os.path.join('d:/Moreday', path)
    if not os.path.exists(full_path):
        url = f"https://drive.google.com/uc?export=download&id={file_id}"
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp, open(full_path, 'wb') as f:
            f.write(resp.read())
            print(f"Downloaded {path}")

