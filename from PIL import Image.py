from PIL import Image
import os
import cv2
import numpy as np
import matplotlib.pyplot as plt

# =============================
# Load gambar asli
# =============================
img_path = "foto_asli.jpg"   # ganti dengan foto kamu
img = Image.open(img_path)

# =============================
# LOSSLESS: PNG
# =============================
lossless_path = "foto_lossless.png"
img.save(lossless_path, format="PNG", optimize=True)

# =============================
# LOSSY: JPEG
# =============================
lossy_path = "foto_lossy.jpg"
img.save(lossy_path, format="JPEG", quality=30)

# =============================
# Ukuran file
# =============================
size_original = os.path.getsize(img_path) / 1024
size_lossless = os.path.getsize(lossless_path) / 1024
size_lossy = os.path.getsize(lossy_path) / 1024

# =============================
# Hitung PSNR
# =============================
original_cv = cv2.imread(img_path)
lossy_cv = cv2.imread(lossy_path)

psnr_value = cv2.PSNR(original_cv, lossy_cv)

# =============================
# Tampilkan hasil
# =============================
plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.imshow(img)
plt.title("Asli")
plt.axis("off")

plt.subplot(1,3,2)
plt.imshow(Image.open(lossless_path))
plt.title("Lossless (PNG)")
plt.axis("off")

plt.subplot(1,3,3)
plt.imshow(Image.open(lossy_path))
plt.title("Lossy (JPEG)")
plt.axis("off")

plt.show()

# =============================
# Cetak analisis
# =============================
print("Ukuran File (KB)")
print(f"Asli     : {size_original:.2f}")
print(f"Lossless : {size_lossless:.2f}")
print(f"Lossy    : {size_lossy:.2f}")

print(f"\nPSNR (Asli vs Lossy JPEG): {psnr_value:.2f} dB")
