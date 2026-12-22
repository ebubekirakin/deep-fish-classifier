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

CSS = """
.gradio-container {
    width: calc(100% - 32px) !important;
    max-width: 1480px !important;
    margin: 24px auto !important;
    background:
        radial-gradient(ellipse at 12% 5%, rgba(43, 190, 205, .20), transparent 32%),
        radial-gradient(ellipse at 92% 16%, rgba(21, 115, 160, .22), transparent 30%),
        linear-gradient(150deg, #071923 0%, #0a2634 50%, #0a1b2a 100%);
    border: 1px solid rgba(125, 220, 232, .18);
    border-radius: 24px;
    padding: clamp(14px, 2vw, 28px) !important;
    box-sizing: border-box !important;
    box-shadow: 0 24px 70px rgba(0, 0, 0, .32);
}
.hero-card {
    padding: clamp(18px, 2.5vw, 34px);
    border: 1px solid rgba(135, 226, 236, .20);
    border-radius: 20px;
    background: linear-gradient(115deg, rgba(15, 73, 88, .92), rgba(13, 43, 62, .84));
}
.hero-title { color: #ecfeff; margin: 0 !important; }
.hero-subtitle { color: #b9e6eb; margin: 7px 0 0 !important; }
.content-row { gap: clamp(12px, 1.5vw, 22px); align-items: stretch; }
.content-row > .column { min-width: 0 !important; }
.step-card {
    border: 1px solid rgba(142, 220, 230, .17);
    border-radius: 18px;
    background: rgba(10, 35, 49, .78);
    padding: clamp(14px, 1.5vw, 22px) !important;
    min-width: 0 !important;
    overflow: hidden;
}
.fish-image { min-width: 0 !important; }
.fish-image img { max-width: 100% !important; max-height: min(56vh, 560px) !important; object-fit: contain !important; }
.step-label {
    color: #8de5e9;
    font-size: 12px;
    font-weight: 700;
    letter-spacing: .12em;
    text-transform: uppercase;
}
#predict-button {
    background: linear-gradient(100deg, #15b8b4, #1689bd) !important;
    border: 0 !important;
    color: white !important;
    font-weight: 700 !important;
    min-height: 50px;
    box-shadow: 0 8px 24px rgba(21, 184, 180, .25);
}
#predict-button:hover { filter: brightness(1.12); }
.small-note { color: #a8c8d0; font-size: 13px; }
footer { display: none !important; }
@media (max-width: 760px) {
    .gradio-container { width: calc(100% - 12px) !important; margin: 6px auto !important; padding: 12px !important; border-radius: 16px; }
    .content-row { flex-direction: column !important; gap: 12px !important; }
    .content-row > .column { width: 100% !important; flex: 1 1 100% !important; }
    .fish-image img { max-height: 46vh !important; }
}
"""

with gr.Blocks(
    theme=gr.themes.Soft(primary_hue="cyan", secondary_hue="blue", neutral_hue="slate"),
    css=CSS,
    title="Balık Türü Tahmini",
) as arayuz:
    gr.Markdown(
        "## 🐟 Balık Türü Tahmini\nFotoğrafını yükle, modeli seç ve en olası türleri gör.",
        elem_classes=["hero-card"],
    )

    with gr.Row(equal_height=False, elem_classes=["content-row"]):
        with gr.Column(scale=6, elem_classes=["step-card"]):
            gr.Markdown("01 · FOTOĞRAF", elem_classes=["step-label"])
            goruntu_girdisi = gr.Image(
                type="pil", label="Balık fotoğrafı", height=420,
                elem_classes=["fish-image"],
            )
        with gr.Column(scale=5, elem_classes=["step-card"]):
            gr.Markdown("02 · MODEL VE TAHMİN", elem_classes=["step-label"])
            model_secimi = gr.Radio(
                choices=list(MODEL_DOSYALARI),
                value="MobileNetV2",
                label="Kullanılacak model",
            )
            tahmin_dugmesi = gr.Button(
                "🐠  Balık türünü tahmin et", variant="primary", elem_id="predict-button"
            )
            sonuc = gr.Label(num_top_classes=3, label="En olası türler")
            gr.Markdown(
                "Tahmin skorları olasılık göstergesidir; kesinlik garantisi değildir.",
                elem_classes=["small-note"],
            )

    tahmin_dugmesi.click(
        fn=tahmin_et,
        inputs=[goruntu_girdisi, model_secimi],
        outputs=sonuc,
    )

if __name__ == "__main__":
    arayuz.launch(server_name="127.0.0.1", share=False)
