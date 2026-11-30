from pypdf import PdfReader
import re

pdf_files = [
    'd:/Moreday/docs/5kwh-brochure.pdf',
    'd:/Moreday/docs/hybrid-inverter.pdf',
    'd:/Moreday/docs/moreday-portable-ess.pdf',
    'd:/Moreday/docs/moreday-catalog.pdf'
]

for pdf_path in pdf_files:
    reader = PdfReader(pdf_path)
    print("Checking", pdf_path)
    for p_idx, page in enumerate(reader.pages[:3]):
        data = page.extract_text() or ""
        if "MOREDAY" in data.upper():
            print(f"  Found 'MOREDAY' text in page {p_idx+1}")

