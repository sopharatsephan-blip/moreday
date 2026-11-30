from PIL import Image

im = Image.open('d:/Moreday/images/2kw-product-infographic.jpg')
# High resolution tight crop of logo
logo_hd = im.crop((55, 78, 336, 136))
logo_hd.save('d:/Moreday/images/moreday_logo_hd.png')
print('moreday_logo_hd size:', logo_hd.size)

