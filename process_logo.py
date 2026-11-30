import numpy as np
from PIL import Image

# Read logo_from_2kw_prod.png
img = Image.open('d:/Moreday/images/logo_from_2kw_prod.png')

# The logo is roughly from x: 20 to 135, y: 15 to 45
crop = img.crop((18, 14, 136, 44))
crop.save('d:/Moreday/images/logo_tight.png')
print("Crop size:", crop.size)
