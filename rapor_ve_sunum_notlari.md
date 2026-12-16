# Görüntü İşleme ile Balık Türü Tespit Sistemi

> **Güncelleme notu (16 Aralık 2026):** Veri bölme yöntemi, çoğaltılmamış kaynak fotoğrafları kullanacak şekilde değiştirildi. Aşağıdaki önceki eğitim/test rakamları yeni protokolle doğrulanmış değildir; Colab notebook’u baştan çalıştırdıktan sonra güncel sonuçlarla değiştirilmelidir.

## 1. Sunum içeriği ve konuşma notları

### Slayt 1 — Görüntü İşleme ile Balık Türü Tespiti

- Balık fotoğrafından tür tahmini yapan ders projesi.
- Dokuz sınıf: Black Sea Sprat, Gilt-Head Bream, Hourse Mackerel, Red Mullet, Red Sea Bream, Sea Bass, Shrimp, Striped Red Mullet ve Trout.
- MobileNetV2, yakın görsel desenleri öğrenen bir CNN (evrişimli ağ) örneği; ViT-Tiny ise görüntüyü küçük parçalara ayıran Transformer modelidir.
- Eğitim Google Colab’da, demo Gradio ile hazırlandı.

**Konuşma metni:** Bu projede bir balık fotoğrafının hangi türe ait olduğunu tahmin eden bir sistem hazırladım. Dokuz türü sınıflandırmak için iki farklı görüntü modeli kullandım. Modelleri aynı veri ayrımıyla eğittim ve sonuçlarını karşılaştırdım.

### Slayt 2 — Problem ve Amaç

- Fotoğraftan türü elle belirlemek zaman alabilir ve kişiden kişiye değişebilir.
- Amaç, yüklenen fotoğraf için en olası üç türü göstermek.
- CNN ve Vision Transformer yaklaşımlarının sonuçları karşılaştırıldı.
- Doğruluk, sınıf bazlı ölçütler, model boyutu ve tahmin süresi incelendi.

**Konuşma metni:** Projenin amacı balık fotoğraflarını otomatik sınıflandırmayı denemekti. Sistem tek bir kesin cevap yerine en olası üç tahmini gösteriyor. Böylece tahminin ne kadar emin olduğunu da görebiliyoruz. Ayrıca iki farklı modelin hız ve başarı farkını inceledim.

### Slayt 3 — Veri Seti

- Kaggle’daki “A Large Scale Fish Dataset” kullanıldı.
- Her sınıfın dış klasöründeki çoğaltılmamış kaynak fotoğraflar kullanıldı; sınıf başına ve toplam görsel sayısı yeni Colab çıktısından eklenecek: [YENİ SONUÇ]. GT maskeleri ve türetilmiş kopyalar kullanılmadı.
- Kaynak fotoğraflar sınıf oranlarını koruyarak train/validation/test olarak %70/%15/%15 ayrıldı: [YENİ SONUÇ].
- Sınıf başına test fotoğrafı sayısı ve toplam test sayısı: [YENİ SONUÇ].

**Konuşma metni:** Veri setinde dokuz balık türü var. Her türün fotoğraf klasörlerini kullandım, GT adı verilen doğru segmentasyon maskelerini dışarıda bıraktım. Train modelin öğrendiği, validation eğitim sırasında kontrol ettiğim, test ise en son ölçüm için ayırdığım kümedir. Sınıf ve test fotoğrafı sayıları notebook çıktısında görülebilir; bu sayılar eski bölmeden farklıdır.

### Slayt 4 — Yöntem: Ön İşleme, CNN ve ViT

- Görseller 224×224 boyutuna getirildi; eğitimde yatay çevirme ve 15 dereceye kadar döndürme uygulandı.
- Transfer learning (hazır model bilgisini yeni türe uyarlama) ile MobileNetV2 CNN ve ViT-Tiny eğitildi.
- İki model de 5 epoch çalıştı (epoch, train verisinin bir tam tur görülmesidir); AdamW kullanıldı. Öğrenme oranı, modelin ağırlıklarını her adımda ne kadar değiştirdiğini belirler: CNN `1e-3`, ViT `3e-4`.
- Validation ve testte rastgele artırma yapılmadı; normalizasyon (renk değerlerini modelin beklediği ölçeğe getirme) her modelin ön eğitimine göre seçildi. ViT görseli 16×16 patch’lere, yani küçük karelere böler.

**Konuşma metni:** Önce tüm fotoğrafları aynı boyuta getirdim. Eğitim fotoğraflarına küçük dönüşümler uygulayarak çeşitlilik ekledim, doğrulama ve test fotoğraflarını değiştirmedim. MobileNetV2 bir CNN’dir ve yerel görsel desenleri öğrenir. ViT-Tiny resmi küçük parçalara ayırıp bu parçalar arasındaki ilişkileri inceler.

### Slayt 5 — Test Sonuçları ve Karışıklık Matrisi

| Model | Test doğruluğu | Macro F1 | Parametre | Ağırlık dosyası | Eğitim süresi | Görsel başına tahmin |
|---|---:|---:|---:|---:|---:|---:|
| MobileNetV2 | [YENİ SONUÇ] | [YENİ SONUÇ] | 2.235.401 | [YENİ SONUÇ] | [YENİ SONUÇ] | [YENİ SONUÇ] |
| ViT-Tiny | [YENİ SONUÇ] | [YENİ SONUÇ] | 5.526.153 | [YENİ SONUÇ] | [YENİ SONUÇ] | [YENİ SONUÇ] |

*Macro F1, her sınıf için hesaplanan F1 değerlerinin eşit ağırlıklı ortalamasıdır.*

- Doğru/yanlış tahmin sayıları yeni çalıştırmanın test çıktısından eklenecek: [YENİ SONUÇ].
- Sınıf bazlı hatalar yeni çalıştırmanın confusion matrix çıktısından yorumlanacak: [YENİ SONUÇ].
- En çok karışan sınıf çifti/çiftleri: [YENİ SONUÇ].
- Modellerin başarı, boyut ve hız farkları yeni karşılaştırma tablosuna göre yorumlanacak: [YENİ SONUÇ].

**Konuşma metni:** Yeni kaynak-fotoğraf ayrımındaki doğruluk, hata sayısı ve süreler notebook yeniden çalıştırılınca eklenecek: [YENİ SONUÇ]. Önceki yüksek skorlar çoğaltılmış görüntüler arasındaki sızıntı ihtimali nedeniyle nihai sonuç olarak kullanılmamalıdır.

### Slayt 6 — Demo ve Sonuç

- Gradio demosunda fotoğraf yüklenip MobileNetV2 veya ViT-Tiny seçilebiliyor; Colab çıktısındaki geçici paylaşım bağlantısı en fazla bir hafta gösterildi.
- Arayüz en olası üç türü olasılıklarıyla gösteriyor.
- Demo örnek tahminleri yeni model ağırlıklarıyla yeniden denenmelidir; gerçek etiketi bilinmeyen bir tahmini doğrulanmış başarı olarak sunmayın.
- Güncel modeller yeniden eğitildikten sonra sonuç farkı eklenecek; veri seti farklı arka plan ve gerçek yaşam fotoğraflarındaki başarıyı garanti etmez.

**Konuşma metni:** Son olarak iki modeli deneyebileceğim basit bir arayüz hazırladım. Kullanıcı fotoğraf yükleyip modeli seçince en olası üç türü görebiliyor. Örnek denemede ilk iki olasılık birbirine çok yakındı; bu, modelin kararsız olabileceğini gösteriyor. Sonuçlar umut verici, ancak daha çeşitli gerçek fotoğraflarla ayrıca değerlendirilmesi gerekir.

## 2. Hocanın sorabileceği sorular ve kısa cevaplar

1. **Transfer learning (aktararak öğrenme) nedir, neden kullandın?**  
   Daha önce büyük bir görüntü koleksiyonunda öğrenmiş modelin bilgisini yeni göreve uyarlamaktır. Sıfırdan öğrenmeye göre daha az veri ve hesaplama gerektirir; bu proje için ücretsiz Colab koşullarına uygundur.

2. **Neden MobileNetV2 ve ViT-Tiny seçildi?**  
   MobileNetV2 hafif bir CNN örneğidir. ViT-Tiny ise danışman hocanın istediği Transformer yaklaşımını küçük bir modelle karşılaştırmamı sağladı. İkisi de önceden eğitilmişti; ViT için daha düşük `3e-4` öğrenme oranı, ağırlıkları daha küçük adımlarla uyarlamak için seçildi.

3. **CNN ile ViT arasındaki temel fark nedir?**  
   CNN küçük filtrelerle yakın bölgelerdeki desenleri öğrenir. ViT görüntüyü patch adı verilen parçalara ayırır ve attention ile parçaların ilişkisini değerlendirir.

4. **Veriyi neden train, validation ve test olarak ayırdın?**  
   Train modelin öğrendiği veridir. Validation eğitim sırasında ilerlemeyi kontrol eder. Test ise model seçimi tamamlandıktan sonra son performansı ölçmek için ayrıdır; bu projede test sonuçları eğitime geri verilmedi.

5. **Stratified ayırma ne işe yarıyor?**  
   Her türün veri içindeki oranını alt kümelerde korumaya çalışır. Böylece testte de dokuz sınıfın her biri temsil edilir.

6. **Accuracy, precision, recall ve F1 ne anlatıyor?**  
   Accuracy tüm tahminlerdeki genel doğru oranıdır. Precision bir sınıf diye tahmin edilenlerin ne kadarının doğru olduğunu, recall o sınıftaki gerçek fotoğrafların ne kadarının bulunduğunu gösterir. F1 precision ve recall’ı birlikte özetler.

7. **Confusion matrix nasıl okunur, sizde ne gösterdi?**  
   Satırlar gerçek, sütunlar tahmin edilen sınıftır; köşegen doğru tahminleri gösterir. Güncel confusion matrix yorumu: [YENİ SONUÇ].

8. **Overfitting (aşırı öğrenme) var mı?**  
   Yeni eğitim/validation eğrileri incelenmeden overfitting hakkında kesin yorum yapılamaz. Önceki eğriler eski veri bölmesine aitti; güncel eğrileri yeniden çalıştırıp değerlendirin.

9. **ViT neden daha yüksek sonuç verdi?**  
   Güncel test sonuçları henüz üretilmedi. Sonuçlar geldiğinde farkı bu veri ayrımıyla sınırlı yorumlayın; tek başına genel üstünlük kanıtı saymayın.

10. **Veri artırma ne işe yaradı ve projeyi nasıl geliştirirdin?**  
    Eğitimde yatay çevirme ve döndürme modele farklı görünümler sunmak için kullanıldı. Gelecekte farklı arka planlardan daha çok fotoğraf toplar, aynı kaynaktan türetilmiş görüntüleri aynı veri kümesinde tutacak bir ayırma yöntemi dener ve dokuz sınıf dışı fotoğrafları tanımama yeteneği eklerdim.

## 3. Sınırlılıklar ve gelecek çalışmalar

1. **Veri çeşitliliği sınırlı:** Dokuz sınıf var ve çekim koşulları, arka planlar ile kamera açıları gerçek hayattaki tüm çeşitliliği yansıtmıyor olabilir. Daha farklı ortam ve cihazlardan fotoğraf eklenebilir.
2. **Önceden artırılmış veri ve olası benzer örnekler:** Veri setinin yayımlanmış açıklaması fotoğrafların çevrilip döndürülerek artırıldığını belirtiyor. Görüntü bazında rastgele bölme, benzer dönüşümlerin train ve testte yer almasına yol açmış olabilir; bu nedenle yüksek test skorları iyimser olabilir. Gelecek çalışmada artırma, kaynak fotoğraflara göre veri ayrıldıktan sonra yapılmalı. [Kaynak veri seti açıklaması](https://github.com/DiclehanOguzhan/A-Large-Scale-Fish-Dataset)
3. **Sınıf kapsamı:** Model yalnızca dokuz türden birini seçiyor. Bilinmeyen bir tür veya balık olmayan görüntü için ayrı “tanınmıyor” seçeneği yok.
4. **Test kapsamı:** Örnek sayısı ve sınıf başına test dağılımı yeni çalıştırma çıktısından alınmalı. Ayrı çekim ortamlarından bağımsız fotoğraflarla ek değerlendirme gerekir.
5. **Çalışma ortamı ve model maliyeti:** Demo Colab açık kaldığı sürece çalışır, paylaşım bağlantısı geçicidir. ViT-Tiny’nin parametre ve dosya boyutu MobileNetV2’den büyük; daha kalıcı kullanımda hız, depolama ve barındırma seçenekleri ayrıca incelenmeli.

## Sonuç özeti

Güncel protokolle yeniden çalıştırma tamamlanmadı. Test doğruluğu, Macro F1, confusion matrix ve süre bilgilerini yeni Colab çıktısından buraya aktarın. Verinin kaynak fotoğraflarla sınırlandırılması kopya sızıntısı riskini azaltır; aynı balığın farklı karelerini ve dar çekim ortamını tamamen ortadan kaldırmaz.
