import cv2

kamera = cv2.VideoCapture(0)        # 0: dahili kamera, harici ise 1 dene
if not kamera.isOpened():
    raise RuntimeError("Kamera açılamadı. İzinleri ve kamera numarasını kontrol edin.")

while True:
    tamam, kare = kamera.read()     # kare: görüntü matrisi
    if not tamam:
        break
    cv2.imshow("Kamera", kare)
    tus = cv2.waitKey(1) & 0xFF
    if tus == ord("s"):             # s: kareyi kaydet
        cv2.imwrite("kamera.jpg", kare)
        print("Kaydedildi:", kare.shape)
    elif tus == ord("q"):           # q: çık
        break

kamera.release()
cv2.destroyAllWindows()