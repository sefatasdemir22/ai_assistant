# core/ai_engine.py
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer, pipeline
from core.config import Config
import torch


class AIBrain:
    """
    Hugging Face tabanlı AI motoru.
    Model yükleme, cevap üretme gibi temel işlevleri içerir.
    """

    def __init__(self, model_name: str = None):
        self.model_name = model_name or Config.HF_MODEL_NAME
        self.device = 0 if torch.cuda.is_available() else -1  # GPU varsa kullan
        print(f"🚀 Model yükleniyor: {self.model_name}")
        print(f"🧠 Kullanılan cihaz: {'GPU' if self.device == 0 else 'CPU'}")

        # Pipeline oluştur
        self.pipeline = pipeline(
            "text2text-generation",
            model=self.model_name,
            tokenizer=self.model_name,
            device=self.device,
            model_kwargs={"cache_dir": Config.CACHE_DIR}
        )

    def generate_response(self, text: str, max_length: int = 100) -> str:
        """
        Kullanıcı girdisine göre modelden yanıt üretir.
        """
        if not text.strip():
            return "Boş bir mesaj gönderdin 🙂"

        result = self.pipeline(text, max_length=max_length, clean_up_tokenization_spaces=True)
        response = result[0]["generated_text"]
        return response.strip()


# Bu dosya tek başına çalıştırılırsa test eder
if __name__ == "__main__":
    ai = AIBrain()
    print("\nModel hazır. Deneme:")
    print("Kullanıcı: Merhaba!")
    print("AI:", ai.generate_response("Merhaba! Nasılsın?"))
