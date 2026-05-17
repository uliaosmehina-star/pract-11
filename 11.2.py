import os
from PIL import Image

if not os.path.exists(("rez11.2")):
    os.makedirs("rez11.2")

good_ex = ['.jpg'],['.png']

for img in os.listdir('.'):
    name, ex = os.path.splitext(img)
    if ex in good_ex:
        img = Image.open(img)
        print(f"Размер: {img.size}")
        print(f"Формат: {img.format}")
        print(f"Цветовая модель: {img.mode}")

