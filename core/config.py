# core/config.py
import os
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

class Config:
    """
    Sistem genelinde kullanılacak ayarları tutar.
    .env dosyası opsiyonel ama varsa otomatik yüklenir.
    """

    # Hugging Face modeli (BlenderBot varsayılan)
    HF_MODEL_NAME = os.getenv("HF_MODEL_NAME", "facebook/blenderbot-400M-distill")

    # Loglama ayarı
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")

    # Yol ayarları
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DATA_DIR = os.path.join(BASE_DIR, "data")
    LOG_DIR = os.path.join(DATA_DIR, "logs")
    CACHE_DIR = os.path.join(DATA_DIR, "cache")

    # Gerekli klasörleri oluştur
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(LOG_DIR, exist_ok=True)
    os.makedirs(CACHE_DIR, exist_ok=True)

    @staticmethod
    def show_config():
        """Debug amaçlı: mevcut konfigürasyonu gösterir."""
        print("=== Config ===")
        print(f"Model: {Config.HF_MODEL_NAME}")
        print(f"Log level: {Config.LOG_LEVEL}")
        print(f"Data dir: {Config.DATA_DIR}")
        print(f"Cache dir: {Config.CACHE_DIR}")
