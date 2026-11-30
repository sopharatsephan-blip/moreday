import os, glob
from pypdf import PdfReader
from PIL import Image

# Search through all extracted images for any image with width > 100 and height between 30 and 300
all_imgs = glob.glob('d:/Moreday/images/**/*.png', recursive=True) + glob.glob('d:/Moreday/images/**/*.jpg', recursive=True)

print(f"Total images: {len(all_imgs)}")
for img_path in all_imgs:
    try:
        im = Image.open(img_path)
        # Check aspect ratio typical for horizontal logo: width / height between 2.5 and 7
        ratio = im.width / max(1, im.height)
        if 2.5 <= ratio <= 6.5 and im.width >= 150:
            print(f"Candidate logo: {img_path} ({im.size}, ratio {ratio:.2f})")
    except:
        pass

