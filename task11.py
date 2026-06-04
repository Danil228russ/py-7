import numpy as np
from PIL import Image

def bw_convert(input_path, output_path):
    img = Image.open(input_path)
    arr = np.array(img)
    gray = 0.2989 * arr[:, :, 0] + 0.5870 * arr[:, :, 1] + 0.1140 * arr[:, :, 2]
    gray = np.round(gray).astype(np.uint8)
    Image.fromarray(gray, mode='L').save(output_path)
    print(f"Готово! {output_path}")

# Создаём тестовое изображение, если нет файла
import os
if not os.path.exists("input.jpg"):
    test_img = Image.new('RGB', (200, 150), color=(100, 150, 200))
    test_img.save("input.jpg")
    print("Создан тестовый файл input.jpg")

# Запуск
bw_convert("input.jpg", "output_bw.jpg")