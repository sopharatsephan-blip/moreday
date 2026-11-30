import os
from pypdf import PdfReader

for doc in ['d:/Moreday/docs/quotation.pdf', 'd:/Moreday/docs/PI.pdf']:
    reader = PdfReader(doc)
    print(doc, "Pages:", len(reader.pages))
    for p_idx, p in enumerate(reader.pages):
        for img_idx, img in enumerate(p.images):
            out_p = f"d:/Moreday/images/doc_{os.path.basename(doc)}_{p_idx}_{img_idx}_{img.name}"
            with open(out_p, 'wb') as f:
                f.write(img.data)
            print("Saved image:", out_p, len(img.data))
