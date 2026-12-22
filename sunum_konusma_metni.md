# Balık Türü Tespit Sistemi — Sunum ve Konuşma Metni

## 1. slayt — Projenin adı ve amacı

**Slaytta yazacaklar**

- Görüntü işleme ile balık türü tespiti
- Bir fotoğraftan tür tahmini
- MobileNetV2 ve ViT-Tiny modellerinin karşılaştırılması

**Konuşma metni**

Merhaba, projem balık fotoğraflarından tür tahmini yapan basit bir görüntü sınıflandırma sistemidir. Kullanıcı bir fotoğraf yüklediğinde model, fotoğrafın hangi balık türüne benzediğini tahmin eder. Projede iki farklı yapay zekâ modeli kullandım: MobileNetV2 ve ViT-Tiny. Amacım bu modelleri aynı veri üzerinde eğitip sonuçlarını karşılaştırmaktı.

## 2. slayt — Problem ve amaç

**Slaytta yazacaklar**

- Fotoğraftan balık türünü otomatik tanıma
- Görüntüler bilgisayarın anlayacağı sayılara dönüştürülür
- Model, görüntüdeki örüntülerden sınıfları öğrenir
- Sonuçlar test verisiyle ölçülür

**Konuşma metni**

Balık türlerini fotoğraftan tanımak insanlar için kolay olabilir; bilgisayarın bunu yapabilmesi için çok sayıda örnek görmesi gerekir. Görüntü işleme, fotoğrafı modelin inceleyebileceği sayısal biçime dönüştürür. Model eğitim sırasında farklı türlere ait görsel özellikleri öğrenmeye çalışır. Sonra daha önce eğitimde kullanılmamış test fotoğraflarındaki başarısı ölçülür.

## 3. slayt — Veri seti

**Slaytta yazacaklar**

- Kaggle: A Large Scale Fish Dataset
- Segmentasyon maskeleri sınıflandırma verisine alınmadı
- 9 ortak balık sınıfı
- Eğitim: 7.650, doğrulama: 1.350, test: 429 fotoğraf
- Türler: Black Sea Sprat, Gilt Head Bream, Horse Mackerel, Red Mullet, Red Sea Bream, Sea Bass, Shrimp, Striped Red Mullet ve Trout

**Konuşma metni**

Veri seti, Kaggle’daki A Large Scale Fish Dataset’tir. İçinde balık fotoğraflarının yanında maske görüntüleri de bulunduğu için sınıflandırmada yalnızca gerçek fotoğrafları kullandım. Eğitim ve dış test klasörlerinde ortak olan dokuz tür projeye alındı. Son bölmede 7.650 görüntü eğitim, 1.350 görüntü doğrulama için kullanıldı; ayrı NA_Fish_Dataset klasöründeki 429 görüntü ise test için ayrıldı.

## 4. slayt — Yöntem

**Slaytta yazacaklar**

- Fotoğraflar 224 × 224 piksele getirildi
- Eğitimde yatay çevirme, döndürme ve renk değişimi uygulandı
- Önceden eğitilmiş MobileNetV2 ve ViT-Tiny kullanıldı
- 5 epoch, batch size 32, AdamW ve Cross-Entropy Loss
- Öğrenme hızı: 0,0001

**Konuşma metni**

Önce bütün fotoğraflar modellerin beklediği 224’e 224 piksel boyutuna getirildi ve normalize edildi. Eğitim sırasında görüntülere küçük rastgele dönüşümler uygulandı; buna veri artırma denir ve modelin aynı görüntünün biraz farklı hâllerini görmesini sağlar. MobileNetV2, görüntüdeki yerel desenleri katmanlar boyunca inceleyen bir CNN modelidir. ViT-Tiny ise görüntüyü küçük parçalara ayırıp bu parçaların ilişkilerini Transformer yapısıyla inceler. İki model de önceden öğrenilmiş ağırlıklardan başladı; bu yönteme transfer learning denir.

## 5. slayt — Sonuçlar

**Slaytta yazacaklar**

| Model | Test doğruluğu | Macro F1 | Eğitim süresi | Parametre | Ağırlık dosyası |
|---|---:|---:|---:|---:|---:|
| MobileNetV2 | %98,6 | %98,7 | 9,3 dk | 2.235.401 | 8,8 MB |
| ViT-Tiny | %100,0 | %100,0 | 9,2 dk | 5.526.153 | 21,1 MB |

- MobileNetV2’de hata özellikle Horse Mackerel ve Red Sea Bream sınıflarının duyarlılığında görüldü
- ViT-Tiny testte 429 fotoğrafın tamamını doğru sınıflandırdı
- Karışıklık matrisinde köşegen hücreler doğru tahminleri gösterir

**Konuşma metni**

Test bölümünde MobileNetV2 yüzde 98,6 doğruluk ve yüzde 98,7 Macro F1 elde etti. ViT-Tiny bu testte yüzde 100 doğruluk ve yüzde 100 Macro F1 verdi; yani bu 429 görüntünün tamamını doğru sınıflandırdı. MobileNetV2’nin sınıf raporunda Horse Mackerel ve Red Sea Bream için duyarlılık yüzde 94’tü; bu sınıflardan bazı örnekleri kaçırdı. ViT-Tiny daha yüksek sonuç verdi, ama daha büyük: parametre sayısı yaklaşık 5,5 milyon ve dosyası 21,1 MB; MobileNetV2 ise yaklaşık 2,2 milyon parametre ve 8,8 MB. Karışıklık matrisinde köşegen üzerindeki sayılar doğru sınıfları, köşegen dışındakiler yanlış sınıflandırmaları gösterir.

## 6. slayt — Demo, sınırlılıklar ve sonuç

**Slaytta yazacaklar**

- Yerel Gradio arayüzü fotoğraf yüklemeyi destekliyor
- İki model arasında seçim yapılabiliyor
- Test klasörü aynı Kaggle veri setinin parçası
- Farklı kaynak ve arka planlarda performans ayrıca ölçülmeli

**Konuşma metni**

Son aşamada modelleri kullanmak için basit bir Gradio arayüzü hazırladım. Fotoğraf yüklenince seçilen model en olası üç sınıfı ve skorlarını gösteriyor. Yüksek test sonucu olumlu olsa da test fotoğrafları tamamen bağımsız, farklı bir veri kaynağından gelmiyor; bunlar aynı Kaggle veri setinin ayrı NA_Fish_Dataset klasöründen. Bu nedenle sonuçlar, internetteki her balık fotoğrafında aynı başarıyı göstereceğini kanıtlamaz. Özellikle arka planı ve çekim koşulu farklı gerçek fotoğraflarda modelin yanılabileceğini gördüm. Daha güvenilir bir sonraki adım, farklı kaynaklardan ve farklı ortamlardan toplanmış, benzer kareleri gruplandırılmış bağımsız fotoğraflarla test etmektir.

## Sunumda dikkat edilecek nokta

Yüzde 100 test doğruluğunu “model her fotoğrafı doğru tanır” diye sunma. Doğru ifade şudur: “ViT-Tiny, bu veri bölmesindeki 429 fotoğrafın tamamını doğru tahmin etti; farklı kaynaklardan gelen fotoğraflardaki genelleme ayrıca test edilmelidir.” Arayüzde gösterilen olasılık değerleri de tahmin skorudur, kesin doğruluk garantisi değildir.
