# modules/text_chat/handler.py
from core.ai_engine import AIBrain
from modules.translator.handler import Translator
import re

class ChatHandler:
    """
    Text Chat modülü.
    Türkçe girdi alır → İngilizceye çevirir → modelle işler → Türkçeye çevirir → çıktıyı sadeleştirir.
    """

    def __init__(self):
        self.ai_engine = AIBrain()
        self.translator = Translator()

    def _clean_turkish_text(self, text: str) -> str:
        """
        Türkçe çeviriyi sadeleştirir ve doğal hale getirir.
        """
        # Gereksiz boşlukları temizle
        text = text.strip()
        # Cümle başını büyük yap
        if text and text[0].islower():
            text = text[0].upper() + text[1:]
        # İngilizce kelimeleri temizle
        text = re.sub(r"\b(yeah|okay|ok|oh|wow|sorry|please|thanks|thank you)\b", "", text, flags=re.IGNORECASE)
        # Fazla boşlukları temizle
        text = re.sub(r"\s{2,}", " ", text)
        # Noktalama sadeleştirme
        text = text.replace(" ,", ",").replace(" .", ".").replace(" !", "!").replace(" ?", "?")
        return text.strip()

    def handle_message(self, message: str) -> str:
        if not message.strip():
            return "⚠️ Lütfen boş bir mesaj göndermeyin."

        try:
            # 1️⃣ Türkçeyi İngilizceye çevir
            english_input = self.translator.translate_to_en(message)

            # 2️⃣ Modelle İngilizce yanıt üret
            english_response = self.ai_engine.generate_response(english_input)

            # 3️⃣ İngilizce cevabı Türkçeye çevir
            turkish_response = self.translator.translate_to_tr(english_response)

            # 4️⃣ Türkçe cevabı sadeleştir
            clean_response = self._clean_turkish_text(turkish_response)

            return clean_response

        except Exception as e:
            return f"❌ Bir hata oluştu: {e}"
