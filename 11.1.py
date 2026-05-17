import os
from PIL import Image, ImageFilter

if not os.path.exists(("rez11.1")):
    os.makedirs("rez11.1")

files = os.listdir('.')

for filename in files:
    if filename.endsnwith('.jpg') or filename.endsnwith('.png'):
        img = Image.open(filename)
        filt = img.filter(ImageFilter.CONTOUR)

        ready = "rez11.1/" + filename
        filt.save(ready)

print("все готово")

