import cv2
import numpy as np
import matplotlib.pyplot as plt

goruntu = cv2.imread("ornek_goruntu.jpg")
if goruntu is None:
    raise FileNotFoundError("Görüntü bulunamadı. Dosya yolunu kontrol edin.")
gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)

# 1) Parlaklık artırma
parlak = np.clip(gri.astype(np.int16) + 50, 0, 255).astype(np.uint8)

# 2) Negatif
negatif = 255 - gri

# 3) Gamma
gamma = 0.5
gamma_goruntu = (255 * (gri / 255.0) ** gamma).astype(np.uint8)

# 4) Kontrast germe
r_min, r_max = int(gri.min()), int(gri.max())
print("r_min:", r_min, " r_max:", r_max)
if r_max > r_min:
    kontrast = ((gri.astype(np.float32) - r_min) / (r_max - r_min) * 255).astype(np.uint8)
else:
    kontrast = gri.copy()

# 5) Eşikleme
T = 127
_, esikleme = cv2.threshold(gri, T, 255, cv2.THRESH_BINARY)

sonuclar = [
    ("Orijinal Gri Görüntü", gri),
    ("Parlaklık Artırma (+50)", parlak),
    ("Negatif Görüntü", negatif),
    ("Gamma Dönüşümü (γ = 0.5)", gamma_goruntu),
    ("Kontrast Germe", kontrast),
    ("Eşikleme (T = 127)", esikleme),
]
plt.figure(figsize=(12, 8))
for i, (baslik, resim) in enumerate(sonuclar, start=1):
    plt.subplot(2, 3, i)
    plt.imshow(resim, cmap="gray", vmin=0, vmax=255)
    plt.title(baslik)
    plt.axis("off")
plt.tight_layout()
plt.show()