import os
from pypdf import PdfReader

docs = [
    'd:/Moreday/docs/moreday-portable-ess.pdf',
    'd:/Moreday/docs/5kwh-brochure.pdf',
    'd:/Moreday/docs/energy-storage-battery.pdf',
    'd:/Moreday/docs/hybrid-inverter.pdf',
    'd:/Moreday/docs/moreday-catalog.pdf'
]

for doc_path in docs:
    if not os.path.exists(doc_path):
        continue
    print("=" * 60)
    print(f"FILE: {os.path.basename(doc_path)}")
    try:
        reader = PdfReader(doc_path)
        print(f"Pages: {len(reader.pages)}")
        full_text = ""
        for i, page in enumerate(reader.pages[:6]): # read first 6 pages
            text = page.extract_text() or ""
            if text.strip():
                print(f"--- PAGE {i+1} ---")
                print(text[:800])
                print("...")
    except Exception as e:
        print("Error:", e)

