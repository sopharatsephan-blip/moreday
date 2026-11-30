from PIL import Image
import numpy as np

# Let's clean the background of logo-cropped.png to create a transparent PNG logo
# Notice in logo-cropped.png:
# Letters M, R, E, D, A, Y are white (#FFFFFF)
# O is bright lime/green (#93C021 or #88C025)
# The background is bluish mountain (#3A6085)

im = Image.open('d:/Moreday/images/logo-cropped.png').convert('RGBA')
arr = np.array(im)

# Let's crop tighter around the logo
# Find non-background pixels by color difference
# We can create two versions:
# 1. Dark text with green O for white navbar
# 2. White text with green O for dark background

print("Image shape:", arr.shape)

