import cv2
import numpy as np


def hicbir_sey(x):
    pass


# TODO: Kendi kaydettiğin PNG dosyasının adını/yolunu buraya yaz!
resim_yolu = "resources/static/test4.png"

# Resmi yükle
orijinal_resim = cv2.imread(resim_yolu)

if orijinal_resim is None:
    print(f"HATA: '{resim_yolu}' dosyası bulunamadı! Lütfen yolu kontrol edin.")
    exit()

# Pencere oluştur
cv2.namedWindow("Renk Ayarlama Paneli")

# HSV sınırları için kaydırıcıları (Trackbar) oluştur
# Hue (Renk tonu): 0-179, Saturation (Doygunluk): 0-255, Value (Parlaklık): 0-255
cv2.createTrackbar("H - Alt", "Renk Ayarlama Paneli", 0, 179, hicbir_sey)
cv2.createTrackbar("S - Alt", "Renk Ayarlama Paneli", 179, 255, hicbir_sey)
cv2.createTrackbar("V - Alt", "Renk Ayarlama Paneli", 189, 255, hicbir_sey)

cv2.createTrackbar("H - Ust", "Renk Ayarlama Paneli", 18, 179, hicbir_sey)
cv2.createTrackbar("S - Ust", "Renk Ayarlama Paneli", 219, 255, hicbir_sey)
cv2.createTrackbar("V - Ust", "Renk Ayarlama Paneli", 205, 255, hicbir_sey)

print("Kullanım: Sadece kırmızı çizgiler BEYAZ kalana kadar barları kaydırın.")
print("Çıkmak için klavyeden 'q' veya 'ESC' tuşuna basın.")

while True:
    # Resmi BGR formatından HSV formatına çevir (Renk filtreleme için şarttır)
    hsv = cv2.cvtColor(orijinal_resim, cv2.COLOR_BGR2HSV)

    # Kaydırıcıların anlık pozisyonlarını al
    h_alt = cv2.getTrackbarPos("H - Alt", "Renk Ayarlama Paneli")
    s_alt = cv2.getTrackbarPos("S - Alt", "Renk Ayarlama Paneli")
    v_alt = cv2.getTrackbarPos("V - Alt", "Renk Ayarlama Paneli")

    h_ust = cv2.getTrackbarPos("H - Ust", "Renk Ayarlama Paneli")
    s_ust = cv2.getTrackbarPos("S - Ust", "Renk Ayarlama Paneli")
    v_ust = cv2.getTrackbarPos("V - Ust", "Renk Ayarlama Paneli")

    # Alt ve üst renk sınır dizilerini oluştur
    alt_sinir = np.array([h_alt, s_alt, v_alt])
    ust_sinir = np.array([h_ust, s_ust, v_ust])

    # Maske uygula (Sınırlar arasını beyaz, dışını siyah yapar)
    blur = cv2.blur(hsv, (8, 8))
    maske = cv2.inRange(blur, alt_sinir, ust_sinir)

    # Maskeyi orijinal resmin üzerinde görerek neyi seçtiğimizi anlamak için bitwise_and uygulayalım
    sonuc = cv2.bitwise_and(orijinal_resim, orijinal_resim, mask=maske)

    # Görüntüleri yan yana koyarak göster (Orijinal ve Maskelenmiş hali)
    # Boyutları çok büyükse pencereleri sığdırmak için küçültebilirsin
    onizleme = np.hstack((cv2.resize(orijinal_resim, (640, 360)), cv2.resize(sonuc, (640, 360))))
    cv2.imshow("Onizleme (Sol: Orijinal | Sag: Filtrelenmis)", onizleme)

    # 'q' veya ESC tuşuna basılırsa döngüden çık
    key = cv2.waitKey(1) & 0xFF
    if key == 27 or key == ord('q'):
        # En son ayarlanan değerleri terminale yazdır ki koda kopyalayabilesin
        print("\n--- BULDUĞUNUZ RENK DEĞERLERİ ---")
        print(f"ALT SINIR: np.array([{h_alt}, {s_alt}, {v_alt}])")
        print(f"UST SINIR: np.array([{h_ust}, {s_ust}, {v_ust}])")
        break

cv2.destroyAllWindows()