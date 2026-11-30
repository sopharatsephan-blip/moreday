import urllib.request
import os

os.makedirs('d:/Moreday/images', exist_ok=True)
os.makedirs('d:/Moreday/docs', exist_ok=True)

downloads = [
    # Images
    ("142sFlVGH9mP1BKbsDSHrl5mJ1lW5adJa", "images/2kw-product.jpg"),
    ("1wBM5QO8RdP6tidPQP-88wYypfmcw2SHh", "images/2kw-product-detail.jpg"),
    ("1SqZEGxVvH0o0cJrOY2Io0AyxTqpxvBuW", "images/2kw-function.jpg"),
    ("1ZgzV52OZclVXT_uBnIgtQsLC2SsbMC6p", "images/2kw-product-infographic.jpg"),
    # PDFs
    ("10xxKD5afCfz3DcWDqv7ynyTu5yiwOEOI", "docs/moreday-portable-ess.pdf"),
    ("1ZtIfZzukBY4KhwC1mjK1kcGXIcUuUEN2", "docs/5kwh-brochure.pdf"),
    ("1uj8eCkj7ZOfw3xEZrtBiFe6QNDm2lSE4", "docs/energy-storage-battery.pdf"),
    ("1asfGVYym1qfyLcuRLZuoJc69FL6NTQZR", "docs/moreday-catalog.pdf"),
    ("1AJSlV-PIl9JhXou-LzRPk4LR_2vGdmGe", "docs/hybrid-inverter.pdf")
]

for file_id, out_path in downloads:
    full_path = os.path.join('d:/Moreday', out_path)
    url = f"https://drive.google.com/uc?export=download&id={file_id}"
    print(f"Downloading {out_path}...")
    try:
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req) as resp, open(full_path, 'wb') as out_file:
            data = resp.read()
            out_file.write(data)
            print(f"  Saved {out_path} ({len(data)} bytes)")
    except Exception as e:
        print(f"  Failed: {e}")

