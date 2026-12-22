# Görüntü İşleme ile Balık Türü Tespit Sistemi

Bu ders projesi fotoğraftaki balık türünü tahmin eder. Kaggle'daki **A Large Scale Fish Dataset** ile dokuz sınıf üzerinde MobileNetV2 ve ViT-Tiny modelleri eğitilmiştir. Colab notebook'u veriyi Colab'a indirir, eğitim ve değerlendirme adımlarını çalıştırır.

## Colab notebook'u

[`balik_turu_tespiti_colab.ipynb`](balik_turu_tespiti_colab.ipynb) dosyasını Google Colab'da açıp hücreleri sırayla çalıştır. Veri seti notebook tarafından KaggleHub üzerinden indirilir; bilgisayardaki ZIP dosyasını Colab'a yüklemek gerekmez.

## Bilgisayarda yerel arayüz

Eğitilmiş iki modelin ağırlıkları ve arayüz ayarları `models/` klasöründedir. İlk kurulumda proje klasöründe terminal açıp çalıştır:

```bash
python -m pip install -r requirements-ui.txt
python arayuz.py
```

Arayüz bilgisayarda yerel olarak açılır. İnternet üzerinden paylaşım bağlantısı oluşturmaz.

## Sunum metni

[`sunum_konusma_metni.md`](sunum_konusma_metni.md) çalıştırılmış notebook sonuçlarına dayalı, sade sunum konuşma metnidir. Test sonuçlarının aynı veri setinin ayrı klasöründen geldiği ve farklı kaynaklardaki performansın ayrıca denenmesi gerektiği not edilmiştir.

## Ücretsiz araçlar

PyTorch, torchvision, timm ve Gradio kullanılmıştır. Colab eğitim için, yerel arayüz ise kaydedilmiş model ağırlıklarıyla tahmin için kullanılır.
