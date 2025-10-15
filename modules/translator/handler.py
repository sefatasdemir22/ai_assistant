# modules/translator/handler.py
from transformers import pipeline
from core.config import Config
import torch
import os

class Translator:
    """
    Türkçe ↔ İngilizce çeviri modülü.
    Local dosyalardan yüklenir (internet gerekmez).
    """

    def __init__(self):
        device = 0 if torch.cuda.is_available() else -1
        print("🌐 Translator modelleri (local) yükleniyor...")

        # Model klasör yolları
        tr_to_en_path = os.path.join(Config.CACHE_DIR, "opus-mt-tr-en")
        en_to_tr_path = os.path.join(Config.CACHE_DIR, "opus-mt-tc-big-en-tr")

        # Kontrol amaçlı yazdıralım
        print(f"🔍 Türkçe→İngilizce model yolu: {tr_to_en_path}")
        print(f"🔍 İngilizce→Türkçe model yolu: {en_to_tr_path}")

        # Türkçe → İngilizce
        self.tr_to_en = pipeline(
            "translation",
            model=tr_to_en_path,
            device=device
        )

        # İngilizce → Türkçe
        self.en_to_tr = pipeline(
            "translation",
            model=en_to_tr_path,
            device=device
        )

    def translate_to_en(self, text: str) -> str:
        result = self.tr_to_en(text)
        return result[0]["translation_text"]

    def translate_to_tr(self, text: str) -> str:
        result = self.en_to_tr(text)
        return result[0]["translation_text"]
