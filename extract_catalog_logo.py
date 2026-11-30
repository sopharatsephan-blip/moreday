from pypdf import PdfReader
import os

reader = PdfReader('d:/Moreday/docs/moreday-catalog.pdf')
print(f"Pages: {len(reader.pages)}")

# Extract images from first 3 pages of catalog
os.makedirs('d:/Moreday/images/catalog', exist_ok=True)
count = 0
for p_idx in range(min(4, len(reader.pages))):
    p = reader.pages[p_idx]
    for img in p.images:
        count += 1
        ext = img.name.split('.')[-1]
        out_p = f"d:/Moreday/images/catalog/cat_p{p_idx+1}_{count}.{ext}"
        with open(out_p, 'wb') as f:
            f.write(img.data)
        print(f"Saved: {out_p} ({len(img.data)} bytes)")

