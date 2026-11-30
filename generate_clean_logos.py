import numpy as np
from PIL import Image

# Load the HD cropped logo
im = Image.open('d:/Moreday/images/moreday_logo_hd.png').convert('RGBA')
arr = np.array(im)

# Let's inspect the colors
# Background is blue: R in 40..80, G in 70..110, B in 110..160
# White letters: R > 200, G > 200, B > 200
# Green 'O': G > 140 and G > R + 20 and G > B + 30

h, w, _ = arr.shape

# Create mask for text and emblem
# We can separate into:
# mask_white (M, R, E, D, A, Y)
# mask_green (O)

r = arr[:, :, 0].astype(float)
g = arr[:, :, 1].astype(float)
b = arr[:, :, 2].astype(float)

# Brightness / luminance
lum = 0.299 * r + 0.587 * g + 0.114 * b

# Green detection: green channel significantly higher than blue and red
is_green = (g > 120) & (g > b * 1.25) & (g > r * 0.9)

# White detection: high luminance and low saturation
sat = np.max(arr[:, :, :3], axis=2) - np.min(arr[:, :, :3], axis=2)
is_white = (lum > 140) & (sat < 50) & (~is_green)

# Let's create an alpha mask for the whole logo
# Smooth thresholding using luminance difference from background
bg_color = np.median(arr[:5, :5, :3], axis=(0, 1))
bg_dist = np.linalg.norm(arr[:, :, :3] - bg_color, axis=2)

# Alpha based on distance from background and luminance
alpha = np.clip((lum - 100) / 100 * 255, 0, 255).astype(np.uint8)
# Refine alpha: if it's white or green, high alpha
alpha = np.where(is_white | is_green, 255, 0).astype(np.uint8)

# Morphological smoothing / antialiasing
from PIL import ImageFilter
alpha_im = Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.6))
alpha_arr = np.array(alpha_im)

# 1. Dark text version (slate #0f172a + green #7ac142) for light navbar
dark_logo = np.zeros((h, w, 4), dtype=np.uint8)
# where is_green, set green color (122, 193, 66)
# where is_white, set dark slate color (15, 23, 42)
green_color = np.array([122, 193, 66]) # #7ac142 Moreday green
slate_color = np.array([15, 23, 42])   # #0f172a slate-900

for c in range(3):
    dark_logo[:, :, c] = np.where(is_green, green_color[c], slate_color[c])

dark_logo[:, :, 3] = alpha_arr

Image.fromarray(dark_logo).save('d:/Moreday/images/moreday-logo-dark.png')
print("Saved moreday-logo-dark.png")

# 2. White text version (white #ffffff + green #8cc63f) for dark background
white_logo = np.zeros((h, w, 4), dtype=np.uint8)
white_color = np.array([255, 255, 255])
green_bright = np.array([132, 204, 22]) # #84cc16 bright lime

for c in range(3):
    white_logo[:, :, c] = np.where(is_green, green_bright[c], white_color[c])

white_logo[:, :, 3] = alpha_arr
Image.fromarray(white_logo).save('d:/Moreday/images/moreday-logo-white.png')
print("Saved moreday-logo-white.png")

