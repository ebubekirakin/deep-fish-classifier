"""Balık türü sınıflandırma modelleri için küçük, yerel Gradio arayüzü."""

import json
from pathlib import Path

import gradio as gr
import timm
import torch
from torchvision import transforms


MODEL_KLASORU = Path(__file__).parent / "models"
CIHAZ = torch.device("cuda" if torch.cuda.is_available() else "cpu")

MODEL_DOSYALARI = {
    "MobileNetV2": ("MobileNetV2.pth", "MobileNetV2_ayarlar.json"),
    "ViT-Tiny": ("ViT-Tiny.pth", "ViT-Tiny_ayarlar.json"),
}

TURKCE_TURLER = {
    "Black Sea Sprat": "Karadeniz çaçası",
    "Gilt Head Bream": "Çipura",
    "Horse Mackerel": "İstavrit",
    "Red Mullet": "Barbunya",
    "Red Sea Bream": "Kırmızı deniz çipurası",
    "Sea Bass": "Levrek",
    "Shrimp": "Karides",
    "Striped Red Mullet": "Tekir",
    "Trout": "Alabalık",
}

modeller = {}
sinif_adlari = None


def modelleri_yukle():
    """Drive'dan indirilen ağırlıkları ve ayarları models klasöründen yükler."""
    global sinif_adlari

    for gorunen_ad, (agirlik_dosyasi, ayar_dosyasi) in MODEL_DOSYALARI.items():
        agirlik_yolu = MODEL_KLASORU / agirlik_dosyasi
        ayar_yolu = MODEL_KLASORU / ayar_dosyasi
        if not agirlik_yolu.exists() or not ayar_yolu.exists():
            raise FileNotFoundError(
                f"{MODEL_KLASORU} içinde {agirlik_dosyasi} ve {ayar_dosyasi} bulunmalı."
            )

        with ayar_yolu.open("r", encoding="utf-8") as dosya:
            ayarlar = json.load(dosya)

        bu_siniflar = ayarlar["class_names"]
        if sinif_adlari is None:
            sinif_adlari = bu_siniflar
        elif sinif_adlari != bu_siniflar:
            raise ValueError("İki modelin sınıf listeleri aynı değil.")

        model = timm.create_model(
            ayarlar["mimari"], pretrained=False, num_classes=len(sinif_adlari)
        )
        try:
            agirliklar = torch.load(agirlik_yolu, map_location="cpu", weights_only=True)
        except TypeError:  # Eski PyTorch sürümleri için
            agirliklar = torch.load(agirlik_yolu, map_location="cpu")
        model.load_state_dict(agirliklar)
        model.to(CIHAZ).eval()

        donusum = transforms.Compose(
            [
                transforms.Resize((int(ayarlar["img_size"]), int(ayarlar["img_size"]))),
                transforms.ToTensor(),
                transforms.Normalize(ayarlar["mean"], ayarlar["std"]),
            ]
        )
        modeller[gorunen_ad] = {"model": model, "donusum": donusum}


def tahmin_et(goruntu, model_adi):
    if goruntu is None:
        return {}

    secim = modeller[model_adi]
    tensor = secim["donusum"](goruntu.convert("RGB")).unsqueeze(0).to(CIHAZ)
    with torch.inference_mode():
        olasiliklar = torch.softmax(secim["model"](tensor).float(), dim=1)[0]

    en_iyi = torch.topk(olasiliklar, k=min(3, len(sinif_adlari)))
    return {
        f"{sinif_adlari[i]} ({TURKCE_TURLER.get(sinif_adlari[i], 'Türkçe adı yok')})": p
        for p, i in zip(
            en_iyi.values.detach().cpu().tolist(),
            en_iyi.indices.detach().cpu().tolist(),
        )
    }


modelleri_yukle()

arayuz = gr.Interface(
    fn=tahmin_et,
    inputs=[
        gr.Image(type="pil", label="Balık fotoğrafı yükle"),
        gr.Radio(list(MODEL_DOSYALARI), value="MobileNetV2", label="Model"),
    ],
    outputs=gr.Label(num_top_classes=3, label="En olası türler"),
    title="Balık Türü Tahmini",
    description="Eğitilmiş MobileNetV2 veya ViT-Tiny modelini seçip fotoğraf yükleyin.",
)

if __name__ == "__main__":
    arayuz.launch(server_name="127.0.0.1", share=False)
