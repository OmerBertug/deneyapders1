import numpy as np

# 1) Python ısınma
a = 10
b = 5
print("Toplam:", a + b)
print("Fark:", a - b)
print("Çarpım:", a * b)
print("Bölüm:", a / b)

# 2) Tek boyutlu dizi ve matris
dizi = np.array([10, 20, 30, 40])
matris = np.array([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])
print("Dizi:", dizi)
print("Matris:\n", matris)

# 3) Matrisin özellikleri
print("Boyut sayısı:", matris.ndim)
print("Şekli:", matris.shape)
print("Veri tipi:", matris.dtype)
print("Eleman sayısı:", matris.size)

# 4) Seçme ve dilimleme
print("Seçilen eleman:", matris[1, 2])
print("Alt bölüm:\n", matris[0:2, 0:2])

# 5) Bütün elemanlara aynı anda işlem
print("50 eklenmiş:\n", matris + 50)
print("2 ile çarpılmış:\n", matris * 2)