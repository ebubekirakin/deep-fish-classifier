# Görüntü İşleme ile Balık Türü Tespit Sistemi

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
- Dokuz sınıfın her birinden 1.000 fotoğrafla toplam 9.000 fotoğraf kullanıldı; GT (doğru maske) klasörleri sınıflandırmaya alınmadı.
- Veri, sınıf oranlarını koruyarak train/validation/test olarak %70/%15/%15 ayrıldı: 6.300 / 1.350 / 1.350 fotoğraf.
- Test raporunda her sınıf için 150 fotoğraf (toplam 1.350) bulunuyor.

**Konuşma metni:** Veri setinde dokuz balık türü var. Her türün fotoğraf klasörlerini kullandım, GT adı verilen doğru segmentasyon maskelerini dışarıda bıraktım. Train modelin öğrendiği, validation eğitim sırasında kontrol ettiğim, test ise en son ölçüm için ayırdığım kümedir. Test raporunda her sınıftan 150 fotoğraf yer alıyor.

### Slayt 4 — Yöntem: Ön İşleme, CNN ve ViT

- Görseller 224×224 boyutuna getirildi; eğitimde yatay çevirme ve 15 dereceye kadar döndürme uygulandı.
- Transfer learning (hazır model bilgisini yeni türe uyarlama) ile MobileNetV2 CNN ve ViT-Tiny eğitildi.
- İki model de 5 epoch çalıştı (epoch, train verisinin bir tam tur görülmesidir); AdamW kullanıldı. Öğrenme oranı, modelin ağırlıklarını her adımda ne kadar değiştirdiğini belirler: CNN `1e-3`, ViT `3e-4`.
- Validation ve testte rastgele artırma yapılmadı; normalizasyon (renk değerlerini modelin beklediği ölçeğe getirme) her modelin ön eğitimine göre seçildi. ViT görseli 16×16 patch’lere, yani küçük karelere böler.

**Konuşma metni:** Önce tüm fotoğrafları aynı boyuta getirdim. Eğitim fotoğraflarına küçük dönüşümler uygulayarak çeşitlilik ekledim, doğrulama ve test fotoğraflarını değiştirmedim. MobileNetV2 bir CNN’dir ve yerel görsel desenleri öğrenir. ViT-Tiny resmi küçük parçalara ayırıp bu parçalar arasındaki ilişkileri inceler.

### Slayt 5 — Test Sonuçları ve Karışıklık Matrisi

| Model | Test doğruluğu | Macro F1 | Parametre | Ağırlık dosyası | Eğitim süresi | Görsel başına tahmin |
|---|---:|---:|---:|---:|---:|---:|
| MobileNetV2 | %99,852 | %99,852 | 2.235.401 | 8,765 MB | 7,313 dk | 1,207 ms |
| ViT-Tiny | %100,000 | %100,000 | 5.526.153 | 21,138 MB | 7,212 dk | 1,394 ms |

*Macro F1, her sınıf için hesaplanan F1 değerlerinin eşit ağırlıklı ortalamasıdır.*

- ViT-Tiny bu test ayrımında 1.350 fotoğrafın tamamını doğru tahmin etti; MobileNetV2 iki fotoğrafı yanlış tahmin etti.
- MobileNetV2’nin iki hatası da gerçek Sea Bass fotoğraflarında: biri Black Sea Sprat, biri Gilt-Head Bream tahmin edildi. ViT-Tiny’de hata görülmedi.
- En çok karışan çiftlerde eşitlik var: Sea Bass ↔ Black Sea Sprat ve Sea Bass ↔ Gilt-Head Bream; her çiftte bir hata.
- ViT-Tiny’nin sonucu 0,148 yüzde puanı daha yüksek; buna karşılık model ve ağırlık dosyası daha büyük, tahmin süresi az miktarda daha uzun.

**Konuşma metni:** Testte MobileNetV2 yüzde 99,852, ViT-Tiny ise yüzde 100 doğruluk elde etti. Aradaki fark yaklaşık 0,15 yüzde puanı; MobileNetV2 yalnızca iki fotoğrafta yanıldı. İki hata da Sea Bass fotoğraflarıydı. ViT-Tiny bu testte tam doğru sonuç verdi ama daha büyük bir model ve fotoğraf başına tahmini biraz daha yavaş.

### Slayt 6 — Demo ve Sonuç

- Gradio demosunda fotoğraf yüklenip MobileNetV2 veya ViT-Tiny seçilebiliyor; Colab çıktısındaki geçici paylaşım bağlantısı en fazla bir hafta gösterildi.
- Arayüz en olası üç türü olasılıklarıyla gösteriyor.
- Örnek bir denemede sonuçlar Trout %51 ve Red Mullet %49 çıktı; gerçek etiketi bilinmediği için tahmin doğrulanmadı.
- Bu test ayrımında ViT-Tiny önde; sonuçlar farklı arka plan ve gerçek yaşam fotoğraflarında aynı başarıyı garanti etmiyor.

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
   Satırlar gerçek, sütunlar tahmin edilen sınıftır; köşegen doğru tahminleri gösterir. MobileNetV2 iki Sea Bass fotoğrafını yanlış sınıflandırdı; ViT-Tiny testte hata yapmadı.

8. **Overfitting (aşırı öğrenme) var mı?**  
   Grafiklerde train başarısı ile validation başarısının belirgin biçimde ayrıştığı klasik bir işaret görülmedi. Ancak bu, gerçek dünyada aşırı öğrenme olmayacağını kanıtlamaz; veri setinin sınırlılıkları da sonucu etkileyebilir.

9. **ViT neden daha yüksek sonuç verdi?**  
   Bu test ayrımında ViT-Tiny iki hatayı da yapmadı, MobileNetV2 ise iki hata yaptı. Fark yalnızca iki fotoğraf olduğu için bunu her durumda ViT daha iyidir diye yorumlamıyorum; mimari fark olası açıklamalardan biridir, tek başına kanıt değildir.

10. **Veri artırma ne işe yaradı ve projeyi nasıl geliştirirdin?**  
    Eğitimde yatay çevirme ve döndürme modele farklı görünümler sunmak için kullanıldı. Gelecekte farklı arka planlardan daha çok fotoğraf toplar, aynı kaynaktan türetilmiş görüntüleri aynı veri kümesinde tutacak bir ayırma yöntemi dener ve dokuz sınıf dışı fotoğrafları tanımama yeteneği eklerdim.

## 3. Sınırlılıklar ve gelecek çalışmalar

1. **Veri çeşitliliği sınırlı:** Dokuz sınıf var ve çekim koşulları, arka planlar ile kamera açıları gerçek hayattaki tüm çeşitliliği yansıtmıyor olabilir. Daha farklı ortam ve cihazlardan fotoğraf eklenebilir.
2. **Önceden artırılmış veri ve olası benzer örnekler:** Veri setinin yayımlanmış açıklaması fotoğrafların çevrilip döndürülerek artırıldığını belirtiyor. Görüntü bazında rastgele bölme, benzer dönüşümlerin train ve testte yer almasına yol açmış olabilir; bu nedenle yüksek test skorları iyimser olabilir. Gelecek çalışmada artırma, kaynak fotoğraflara göre veri ayrıldıktan sonra yapılmalı. [Kaynak veri seti açıklaması](https://github.com/DiclehanOguzhan/A-Large-Scale-Fish-Dataset)
3. **Sınıf kapsamı:** Model yalnızca dokuz türden birini seçiyor. Bilinmeyen bir tür veya balık olmayan görüntü için ayrı “tanınmıyor” seçeneği yok.
4. **Test kapsamı:** Testte her sınıftan 150 görsel vardı. Bu sonuçlar bu veri ayrımını anlatır; daha geniş ve bağımsız bir veri üzerinde ayrıca doğrulama gerekir.
5. **Çalışma ortamı ve model maliyeti:** Demo Colab açık kaldığı sürece çalışır, paylaşım bağlantısı geçicidir. ViT-Tiny’nin parametre ve dosya boyutu MobileNetV2’den büyük; daha kalıcı kullanımda hız, depolama ve barındırma seçenekleri ayrıca incelenmeli.

## Sonuç özeti

Bu test ayrımında ViT-Tiny %100, MobileNetV2 %99,852 test doğruluğuna ulaştı. Fark küçük olup MobileNetV2’nin iki Sea Bass hatasından kaynaklandı. ViT-Tiny biraz daha büyük ve tahmin başına biraz daha yavaş olduğundan, hangi modelin tercih edileceği yalnızca doğruluğa değil çalışma gereksinimlerine de bağlıdır. Veri setinin artırma geçmişi ve kontrollü yapısı nedeniyle sonuçları tüm gerçek yaşam koşullarına genellememek gerekir.
