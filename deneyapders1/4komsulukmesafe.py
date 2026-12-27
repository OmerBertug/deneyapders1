import cv2
import numpy as np
import matplotlib.pyplot as plt

goruntu = cv2.imread("cesme.jpg")
if goruntu is None:
    raise FileNotFoundError("Görüntü bulunamadı. Dosya yolunu kontrol edin.")

x, y = 10, 50
piksel = goruntu[y, x]              # önce satır (y), sonra sütun (x)
print("Pikselin BGR değeri:", piksel)
print("Mavi:", piksel[0], " Yeşil:", piksel[1], " Kırmızı:", piksel[2])

rgb = cv2.cvtColor(goruntu, cv2.COLOR_BGR2RGB)
gri = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)   # BGR görüntüden griye

plt.figure(figsize=(12, 5))
plt.subplot(1, 2, 1)
plt.imshow(rgb)
plt.title("Orijinal Renkli Görüntü")
plt.axis("off")
plt.subplot(1, 2, 2)
plt.imshow(gri, cmap="gray", vmin=0, vmax=255)
plt.title("Gri Seviye Görüntü")
plt.axis("off")
plt.show()

# 4'lü komşuluk: üst, alt, sol, sağ
komsuluk_4 = np.array([gri[y-1, x], gri[y+1, x],
                       gri[y, x-1], gri[y, x+1]])
# Diyagonal: sol üst, sağ üst, sol alt, sağ alt
diyagonal = np.array([gri[y-1, x-1], gri[y-1, x+1],
                      gri[y+1, x-1], gri[y+1, x+1]])
print("Merkez:", gri[y, x])
print("4'lü komşuluk:", komsuluk_4)
print("Diyagonal komşuluk:", diyagonal)

# İki piksel arası mesafe
x1, y1 = 10, 50
x2, y2 = 60, 80
D_e = np.sqrt((x2 - x1)**2 + (y2 - y1)**2)
D_4 = abs(x2 - x1) + abs(y2 - y1)
D_8 = max(abs(x2 - x1), abs(y2 - y1))
print("Öklid:", D_e)
print("Manhattan:", D_4)
print("Satranç Tahtası:", D_8)