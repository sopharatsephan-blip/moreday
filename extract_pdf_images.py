import os
from pypdf import PdfReader

def extract_images_from_pdf(pdf_path, output_dir, prefix):
    os.makedirs(output_dir, exist_ok=True)
    reader = PdfReader(pdf_path)
    count = 0
    for page_idx, page in enumerate(reader.pages):
        for img_idx, img_obj in enumerate(page.images):
            count += 1
            ext = img_obj.name.split('.')[-1]
            out_file = os.path.join(output_dir, f"{prefix}_p{page_idx+1}_{count}.{ext}")
            with open(out_file, 'wb') as f:
                f.write(img_obj.data)
            print(f"Extracted: {out_file} ({len(img_obj.data)} bytes)")

extract_images_from_pdf('d:/Moreday/docs/5kwh-brochure.pdf', 'd:/Moreday/images', 'wall_5kwh')
extract_images_from_pdf('d:/Moreday/docs/hybrid-inverter.pdf', 'd:/Moreday/images', 'inverter')
extract_images_from_pdf('d:/Moreday/docs/energy-storage-battery.pdf', 'd:/Moreday/images', 'battery_ess')

