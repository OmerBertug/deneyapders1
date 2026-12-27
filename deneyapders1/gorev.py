import cv2
import matplotlib.pyplot as plt 
import numpy as np
from matplotlib.widgets import Slider

goruntu = cv2.imread("ornek_goruntu.jpg")
if goruntu is None:
    raise FileNotFoundError("Görüntü bulunamadı")


foto = cv2.cvtColor(goruntu, cv2.COLOR_BGR2GRAY)

gamma = 0.5
gamma_foto = (255 * (foto / 255.0) ** gamma).astype(np.uint8)

plt.figure(figsize=(12, 5))
plt.subplot(1,2,1)
plt.imshow(foto, cmap="gray", vmin=0, vmax=255)
plt.title("Orijinal Görüntü")
plt.axis("off")
plt.subplot(1, 2, 2)
gosterge = plt.imshow(gamma_foto, cmap="gray", vmin=0, vmax=255)
plt.title("Gammalı Görüntü")
plt.axis("off")

slider_alani = plt.axes([0.25, 0.08, 0.5, 0.04])
gamma_slider = Slider(
    ax=slider_alani,
    label="Gamma",
    valmin=0.1,      # En düşük gamma
    valmax=3.0,      # En yüksek gamma
    valinit=gamma,
    valstep=0.05     # Her adımda ne kadar değişsin
)

def guncelle(yeni_gamma):
    yeni_foto = (255 * (foto / 255.0) ** yeni_gamma).astype(np.uint8)
    gosterge.set_data(yeni_foto)
    baslik.set_text(f"Gammalı Görüntü (γ = {yeni_gamma:.2f})")
    fig.canvas.draw_idle()  # Ekranı akıcı şekilde yenile

gamma_slider.on_changed(guncelle)
plt.show()
