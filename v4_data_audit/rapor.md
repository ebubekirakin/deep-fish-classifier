# V4 güncel veri seti denetimi

## Arşivdeki değişiklik

Güncel arşiv: `Fish_Dataset_augmented.zip` (**3.45 GiB**, sıkıştırılmış). Orijinale dokunmadan üç ayrı V4 paketi hazırlandı: `Fish_Dataset_v4_curated.zip` mevcut veri yapısını koruyup yalnızca 224 yeni 01001+ RGB ekini dışarıda bırakır; `Fish_Dataset_v4_sources_only.zip` yalnızca 430 NA kaynak fotoğrafını içerir; `Fish_Dataset_v4_unverified_additions.zip` dışarı alınan 224 ek görseli ayrı tutar. Böylece veri kaybı yoktur ve ekler ana fold verisine karışmaz.

Colab denetim notebook’u hafif kaynak paketini kullanır; ek arşiv isteğe bağlıdır. Tam curated kopyada eski augmented görüntüler ve maskeler korunur, yalnızca 224 yeni ek çıkarılmıştır. Arşiv yapısında `NA_Fish_Dataset` hâlâ 430 kaynak dosya içeriyor. Eklenenler, `Fish_Dataset/Fish_Dataset/<sınıf>/<sınıf>/01001+` altında **224 augmented RGB görsel**. Her sınıfta mevcut 1000’e ek olarak 15–29 görüntü var. `... GT` klasörlerinde sınıf başına 1000 maske var; yeni 224 görsel için ek maske görünmüyor.

| Sınıf | NA kaynak | Yeni augmented ek | Bölme için kaynak grup sayısı (pHash ≤6) | Fold 1 | Fold 2 | Fold 3 | Fold 4 | Fold 5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Black Sea Sprat | 50 | 25 | 11 | 10 | 10 | 9 | 10 | 50 |
| Gilt Head Bream | 50 | 29 | 10 | 11 | 11 | 10 | 8 | 47 |
| Horse Mackerel | 50 | 25 | 9 | 8 | 11 | 10 | 12 | 46 |
| Red Mullet | 50 | 25 | 11 | 10 | 10 | 10 | 9 | 47 |
| Red Sea Bream | 50 | 25 | 9 | 9 | 12 | 9 | 11 | 47 |
| Sea Bass | 50 | 25 | 10 | 11 | 9 | 10 | 10 | 47 |
| Shrimp | 50 | 28 | 10 | 10 | 12 | 8 | 10 | 31 |
| Striped Red Mullet | 50 | 15 | 10 | 8 | 14 | 8 | 10 | 42 |
| Trout | 30 | 27 | 6 | 7 | 5 | 6 | 6 | 29 |

**Toplam:** 430 NA kaynak fotoğraf; 224 yeni augmented ek; 386 geçici pHash bölme grubu. Fold toplamları: **86 / 84 / 94 / 80 / 86**. Bu split önceki NA fotoğrafları için pHash ≤6 kuralına dayanıyor; yeni augmented dosyalar fold’a katılmıyor.

## Yeni eklerin kaynakla benzerliği

Eklenen 224 görselin pHash’i aynı sınıftaki 430 NA kaynak fotoğrafla karşılaştırıldı. **Yalnızca 1 ek görsel** pHash uzaklığı ≤12 ile bir NA kaynağa yaklaştı: Horse Mackerel `01005.png` ↔ `NA_Fish_Dataset/Horse Mackerel/00007.png`, uzaklık 12/64. Diğer 223 ekin en yakın pHash uzaklığı 14–28 aralığında. Bu eşleştirme olasılık adayıdır; aynı balık olduğunun kanıtı değildir.

Ek görselleri 430 bağımsız kaynak fotoğraf gibi saymadım. Dosyalar artırılmış klasöründe, 01001+ numaralı ve ek GT eşleri yok; üretim/çekim kökeni bilinmiyor. pHash tek yakın eşleşme de bu ekleri doğrudan kaynak/fold verisine katmak için yeterli değil. Kaynak bağlantıları doğrulanana kadar bunları eğitim veya test fold’larına katmak güvenilir olmaz.

## Grup ve fold denetimi

- Birebir kopya: Striped Red Mullet `00016.png` ve `00045.png`; aynı SHA-256 / RGB pikselleri. 430 kaydın en az iki tanesi aynı görsel, dolayısıyla en fazla 429 farklı piksel görüntüsü var.
- Güçlü ama doğrulanmamış adaylar: Sea Bass `25.JPG`–`26.JPG`, Shrimp `00005.png`–`00006.png`; kullanıcı incelemesine bırakıldı.
- Mevcut eski beşli sıra/kaba özet kuralında pHash ≤6 olan dokuz çapraz-fold aday vardı. Yeni pHash ≤6 gruplamasıyla bu eşik için çapraz-fold aday sayısı sıfır.
- Eşik üstü pHash 7–12 benzerlikleri halen belirsizdir. Önceki splitte bu aralıkta 181 çapraz-fold aday bulundu; bunlar kesin kopya sayılmaz ancak görsel raporunda incelenmelidir.
- pHash ≤6 ile oluşan 386 grup, **386 bağımsız balık demek değildir**; sadece benzerlik temelli korumalı bölme gruplarıdır.

Tam temizlenmiş kopya: [`Fish_Dataset_v4_curated.zip`](../Fish_Dataset_v4_curated.zip). V4 kaynak paketi: [`Fish_Dataset_v4_sources_only.zip`](../Fish_Dataset_v4_sources_only.zip). Ayrılmış ek görseller: [`Fish_Dataset_v4_unverified_additions.zip`](../Fish_Dataset_v4_unverified_additions.zip). Eklerin listesi: [`eklenen_gorsel_manifesti.csv`](eklenen_gorsel_manifesti.csv). Görsel çift galerisi: [`gorsel_karsilastirma_raporu.html`](gorsel_karsilastirma_raporu.html). Colab veri denetim notebook’u: [`balik_turu_tespiti_v4.ipynb`](../balik_turu_tespiti_v4.ipynb). Model eğitimi yapılmaz.
