import cv2
import matplotlib.pyplot as plt

goruntu = cv2.imread("cesme.jpg")
if goruntu is None:
    raise FileNotFoundError("Görüntü bulunamadı. Dosya yolunu kontrol edin.")

print("Veri türü:", type(goruntu))
print("Dizi veri tipi:", goruntu.dtype)
print("Görüntü boyutları:", goruntu.shape)
print("Toplam eleman sayısı:", goruntu.size)
print("Toplam piksel sayısı:", goruntu.shape[0] * goruntu.shape[1])

# OpenCV BGR okur, Matplotlib RGB bekler
rgb_goruntu = cv2.cvtColor(goruntu, cv2.COLOR_BGR2RGB)
plt.imshow(rgb_goruntu)
plt.title("Orijinal Görüntü")
plt.axis("off")
plt.show()