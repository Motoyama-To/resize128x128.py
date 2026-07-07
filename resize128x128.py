import os
import cv2
import numpy as np

ROOT_DIR = "animal_parts"
IMAGE_SIZE = (128, 128)
IMAGE_EXTS = (".png", ".jpg", ".jpeg", ".bmp")

def resize_with_padding(img, size=(128, 128), pad_color=(0, 0, 0)):
    h, w = img.shape[:2]
    target_w, target_h = size

    scale = min(target_w / w, target_h / h)

    new_w = int(w * scale)
    new_h = int(h * scale)

    resized = cv2.resize(img, (new_w, new_h), interpolation=cv2.INTER_CUBIC)

    canvas = np.full((target_h, target_w, 3), pad_color, dtype=np.uint8)

    x_offset = (target_w - new_w) // 2
    y_offset = (target_h - new_h) // 2

    canvas[y_offset:y_offset + new_h, x_offset:x_offset + new_w] = resized

    return canvas

count = 0

for root, dirs, files in os.walk(ROOT_DIR):
    for file in files:
        if file.lower().endswith(IMAGE_EXTS):
            path = os.path.join(root, file)

            img = cv2.imread(path)

            if img is None:
                print(f"読み込み失敗: {path}")
                continue

            img_128 = resize_with_padding(img, IMAGE_SIZE)

            cv2.imwrite(path, img_128)

            count += 1
            print(f"変換: {path}")

print(f"\n完了：{count}枚の画像を128×128に変換しました。")
