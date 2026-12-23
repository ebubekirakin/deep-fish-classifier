# Balık Türü Tahmini — Sade Sunum Metni

## 1. slayt — Proje

**Slaytta**

- Balık fotoğrafından tür tahmini
- İki model: MobileNetV2 ve ViT-Tiny
- Sonuçları gösteren basit bir arayüz

**Anlatım**

Merhaba, projem fotoğrafa bakarak balığın türünü tahmin ediyor. Kullanıcı bir fotoğraf yüklüyor ve bilgisayar en çok benzeyen türleri gösteriyor. İki farklı model denedim: MobileNetV2 ve ViT-Tiny. Son bölümde de bu modelleri kolayca denemek için küçük bir arayüz hazırladım.

## 2. slayt — Neyi çözmeye çalıştım?

**Slaytta**

- Bilgisayarın fotoğraftaki balığı tanımasını sağlamak
- Dokuz türü birbirinden ayırmayı denemek
- Modellerin tahminlerini karşılaştırmak

**Anlatım**

Bir fotoğraftaki balık türünü bilgisayarın bulmasını istedim. Bilgisayar fotoğrafa insan gibi bakmıyor; görüntüyü sayılara çevirip bu sayılardaki şekil ve renk örüntülerini öğreniyor. Eğitim sırasında balık fotoğraflarını ve doğru tür adlarını gösterdim. Sonra modelin daha önce eğitimde kullanmadığı fotoğraflarda ne kadar başarılı olduğunu ölçtüm.

## 3. slayt — Fotoğraflar

**Slaytta**

- Kaggle’daki A Large Scale Fish Dataset
- Dokuz sınıf: çaça, çipura, istavrit, barbunya, kırmızı deniz çipurası, levrek, karides, tekir ve alabalık
- Train: 7.650, validation: 1.350, test: 429 fotoğraf

**Anlatım**

Fotoğrafları Kaggle’daki A Large Scale Fish Dataset’ten aldım. Veri setinde balık fotoğraflarının yanında siyah beyaz maske dosyaları da vardı; sınıflandırma için gerçek fotoğrafları kullandım. Dokuz ortak tür üzerinde çalıştım. 7.650 fotoğraf modele öğretmek, 1.350 fotoğraf eğitim sırasında kontrol etmek için ayrıldı. Son 429 fotoğrafı da en son test için kullandım.

## 4. slayt — Modeller nasıl çalıştı?

**Slaytta**

- Fotoğrafları eşit boyuta getirdim
- MobileNetV2: CNN türünde bir model
- ViT-Tiny: görüntüyü küçük parçalara ayıran başka bir model
- İki model de hazır bilgiyle başlayıp balık fotoğraflarına uyarlandı

**Anlatım**

Evet, projede CNN kullandım. CNN, görüntü tanımada kullanılan bir yöntem ailesinin genel adıdır; MobileNetV2 ise bu aileden seçtiğim belirli modelin adıdır. Yani MobileNetV2, kullandığım CNN modelidir. ViT-Tiny ise farklı bir yöntem kullanır: fotoğrafı küçük karelere ayırır ve bu kareleri birlikte değerlendirir. İki model de daha önce başka görüntüler üzerinde eğitilmişti; ben onları balık türlerini tanımaya uyarladım. Fotoğrafları aynı boyuta getirdim ve eğitim sırasında bazılarını hafifçe döndürüp çevirdim ki model farklı görünümleri de görsün.

## 5. slayt — Sonuçlar

**Slaytta**

| Model | Testte doğru tahmin | Model dosyası | Eğitim süresi |
|---|---:|---:|---:|
| MobileNetV2 (CNN) | %98,6 | 8,8 MB | 9,3 dakika |
| ViT-Tiny | %100,0 | 21,1 MB | 9,2 dakika |

- Testte ViT-Tiny 429 fotoğrafın tamamını doğru bildi
- MobileNetV2 yaklaşık 6 fotoğrafı yanlış tahmin etti
- Karışıklık matrisinde çapraz hücreler yanlış tahminleri gösterir

**Anlatım**

Doğruluk, modelin bütün test fotoğraflarının ne kadarını doğru bildiğini söyler. MobileNetV2 yüzde 98,6 doğruluk elde etti; 429 fotoğrafın altısını karıştırdı. ViT-Tiny bu test grubunda 429 fotoğrafın hepsini doğru tahmin etti. Ancak ViT-Tiny’nin dosyası daha büyük: MobileNetV2’nin dosyası 8,8 MB, ViT-Tiny’nin 21,1 MB. Karışıklık matrisinde çapraz çizgi üzerindeki değerler doğru tahminleri, diğer kutular yanlış tahminleri gösterir. Bu sonuçlar yalnızca kullandığım test fotoğrafları için geçerlidir.

## 6. slayt — Arayüz ve sınırlamalar

**Slaytta**

- Fotoğraf yükle, model seç, tahminleri gör
- Arayüz bilgisayarda yerel çalışıyor
- Test fotoğrafları aynı veri setinin ayrı klasöründen
- Başka ortam fotoğraflarında model yanılabilir

**Anlatım**

Son olarak yerel çalışan basit bir arayüz hazırladım. Fotoğrafı yüklüyor, MobileNetV2 veya ViT-Tiny’yi seçiyor ve en olası türleri görüyorum. Test için kullandığım fotoğraflar başka bir veri kaynağından değil, aynı Kaggle veri setinin ayrı klasöründen geliyor. Bu yüzden yüzde 100 sonucu model her yeni fotoğrafı doğru bilecek anlamına gelmiyor. Arka planı farklı bir fotoğrafta model yanılabilir; tahmin yüzdesi de kesin doğruluk garantisi değildir.

## Terimleri kısaca hatırlamak için

- **CNN:** Fotoğraflardaki küçük şekil ve desenleri tanımaya çalışan model ailesi.
- **MobileNetV2:** Bu projede kullandığım CNN modelinin adı; görece hafif bir modeldir.
- **ViT-Tiny:** Fotoğrafı küçük parçalara bölerek inceleyen ikinci model.
- **Eğitim:** Modele örnek fotoğraflar gösterip türleri öğrenmesini sağlama işi.
- **Test:** Eğitim bittikten sonra modelin daha önce görmediği ayrılmış fotoğraflarda denenmesi.
- **Doğruluk:** Test fotoğraflarının ne kadarının doğru tahmin edildiği.
- **Macro F1:** Her türün başarısını ayrı ayrı hesaba katan ek bir ölçü. Bu çalışmada MobileNetV2 için %98,7, ViT-Tiny için %100,0 çıktı.

## Hocaya sonuçları anlatırken

“ViT-Tiny bu test bölümünde yüzde 100 doğruluk aldı” demek doğru. “Model her balık fotoğrafını doğru tanır” demek doğru değil; farklı kamera, arka plan ve kaynaklardan gelen fotoğraflarla daha fazla test yapmak gerekir.
