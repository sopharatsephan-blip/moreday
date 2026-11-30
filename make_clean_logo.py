import numpy as np
from PIL import Image

# Read moreday_logo_hd.png
im = Image.open('d:/Moreday/images/moreday_logo_hd.png').convert('RGBA')
arr = np.array(im)

h, w, _ = arr.shape

r = arr[:, :, 0].astype(float)
g = arr[:, :, 1].astype(float)
b = arr[:, :, 2].astype(float)

# Background is the mountain blue sky
# Sample top-left and top-right corners
bg_color = np.array([55.0, 85.0, 130.0])

# Green detection:
# In the 'O', green has high green and lower blue/red
is_green = (g > 140) & (g > r * 0.95) & (g > b * 1.3)

# White detection:
# High brightness across all channels (r, g, b all high and close to each other)
is_white = (r > 160) & (g > 170) & (b > 180) & (np.abs(r - b) < 60) & (~is_green)

# For edge antialiasing, calculate distance from background
dist = np.linalg.norm(arr[:, :, :3] - bg_color, axis=2)

# Create high-res 4x upscale for supersampling & smooth antialiased edges
im_large = im.resize((w * 4, h * 4), Image.LANCZOS)
arr_large = np.array(im_large)

r_l = arr_large[:, :, 0].astype(float)
g_l = arr_large[:, :, 1].astype(float)
b_l = arr_large[:, :, 2].astype(float)

# In the upscaled image:
# Green mask:
green_mask = (g_l > 130) & (g_l > b_l * 1.25) & (g_l > r_l * 0.95)
# White/Letter mask:
white_mask = (r_l > 155) & (g_l > 165) & (b_l > 175) & (np.abs(r_l - b_l) < 60) & (~green_mask)

# Refine bounds: find bounding box of the logo
active_mask = green_mask | white_mask

# 1. Create transparent logo with DARK text (for light navbar)
logo_dark = np.zeros((h * 4, w * 4, 4), dtype=np.uint8)

# Color values
c_green = np.array([34, 197, 94])   # #22c55e (Moreday fresh green)
c_dark  = np.array([15, 23, 42])    # #0f172a (Slate 900)

for ch in range(3):
    logo_dark[:, :, ch] = np.where(green_mask, c_green[ch], c_dark[ch])

# Alpha: 255 where active
logo_dark[:, :, 3] = np.where(active_mask, 255, 0).astype(np.uint8)

# Downscale with high quality antialiasing
im_dark_clean = Image.fromarray(logo_dark).resize((w * 2, h * 2), Image.LANCZOS)
im_dark_clean.save('d:/Moreday/images/moreday-logo.png')
print("Saved d:/Moreday/images/moreday-logo.png", im_dark_clean.size)

# 2. Create transparent logo with WHITE text (for dark headers/footers)
logo_white = np.zeros((h * 4, w * 4, 4), dtype=np.uint8)
c_white = np.array([255, 255, 255])
c_green_bright = np.array([74, 222, 128]) # #4ade80 (bright mint green)

for ch in range(3):
    logo_white[:, :, ch] = np.where(green_mask, c_green_bright[ch], c_white[ch])

logo_white[:, :, 3] = np.where(active_mask, 255, 0).astype(np.uint8)
im_white_clean = Image.fromarray(logo_white).resize((w * 2, h * 2), Image.LANCZOS)
im_white_clean.save('d:/Moreday/images/moreday-logo-white.png')
print("Saved d:/Moreday/images/moreday-logo-white.png", im_white_clean.size)

