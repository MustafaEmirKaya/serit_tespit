# Şerit Tespit Uygulaması (OpenCV & Hough Transform)

Python ve OpenCV kullanılarak geliştirilmiş, yol videoları üzerinden şerit çizgilerini gerçek zamanlı olarak tespit edip görselleştiren bir bilgisayarlı görü uygulamasıdır.

## Nasıl Çalışır?

`serit_tespit.py` betiği her video karesini sırasıyla şu adımlardan geçirir:

1. **Gri Tonlamaya Çevirme:** Görüntü `cv2.cvtColor` ile gri seviyeye dönüştürülür.
2. **Kenar Tespiti (Canny):** `cv2.Canny` filtresi ile yoğunluk değişimlerinden şerit ve yol kenarları belirlenir.
3. **İlgi Alanı Maskeleme (ROI):** Görüntünün alt kısmındaki yol bölgesini kapsayan dörtgen maske (`[(0, heigth), (width/2, heigth/2), (width, heigth/2), (width, heigth)]`) uygulanarak gereksiz arka plan kenarları elenir.
4. **Olasılıksal Hough Dönüşümü (`HoughLinesP`):** Maskelenmiş kenar görüntüsündeki düz çizgi segmentleri tespit edilir.
5. **Çizim ve Birleştirme:** Bulunan çizgiler boş bir katmana çizilir ve `cv2.addWeighted` ile orijinal görüntü üzerine bindirilir.

## Proje Yapısı

```text
├── serit_tespit.py   # Ana şerit tespit ve görüntü işleme betiği
├── video_1.mp4       # Yüksek/dron açılı, çift sarı orta çizgili ve araç geçişli yol test videosu
├── video_2.mp4       # Virajlı, sarı sol ve beyaz sağ çizgili dağlık/çöl yolu test videosu
└── README.md         # Proje dokümantasyonu
```

## Kurulum

Projenin çalışması için **OpenCV** (`cv2`) ve **NumPy** kütüphanelerinin yüklü olması gerekir. Tercih ettiğiniz ortama göre aşağıdaki yöntemlerden birini kullanabilirsiniz:

### 1. `pip` ile Kurulum
```bash
pip install opencv-python numpy
```

### 2. Anaconda / Conda ile Kurulum
```bash
conda create -n serit_tespit python=3.10 -y
conda activate serit_tespit
conda install numpy -y
pip install opencv-python
```

### Kurulumu Doğrulama
```bash
python -c "import cv2, numpy as np; print('OpenCV:', cv2.__version__, 'NumPy:', np.__version__)"
```

## Kullanım

1. `serit_tespit.py` içerisindeki `cv2.VideoCapture(...)` satırında test etmek istediğiniz video dosyasının adını kontrol edin (kodda varsayılan olarak `"video1.mp4"` yazmaktadır; depo dosyalarıyla eşleşmesi için `"video_1.mp4"` veya `"video_2.mp4"` olarak güncelleyebilirsiniz).
2. Betiği çalıştırın:
   ```bash
   python serit_tespit.py
   ```
3. Video penceresini kapatıp çıkmak için **`q`** tuşuna basın.
