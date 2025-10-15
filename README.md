# 🧠 AI Assistant

AI Assistant, modüler yapıda tasarlanmış, tamamen lokal çalışabilen ve Türkçe dil desteğine sahip bir yapay zekâ asistanıdır.
Proje, **Hugging Face Transformers** tabanlı modellerle çalışır ve kolayca genişletilebilir bir mimariye sahiptir.

---

## ⚙️ Özellikler

* **Tamamen modüler yapı:** Her bileşen (chat, çeviri, görsel açıklama vb.) ayrı bir modül olarak tasarlanmıştır.
* **Türkçe ↔ İngilizce çeviri sistemi:** Helsinki-NLP modelleriyle local olarak çalışır.
* **Offline çalışma desteği:** İnternete gerek kalmadan model cache’lerinden çalışabilir.
* **Geliştirici dostu:** Açık, anlaşılır klasör yapısı ve yorumlanabilir kod mimarisi.
* **Doğal dil filtresi:** Yanıtlar sadeleştirilip Türkçe’ye uygun hale getirilir.
* **Kolay genişletilebilirlik:** Yeni modüller (ör. summarizer, sentiment analyzer) kolayca eklenebilir.

---

## 🧩 Klasör Yapısı

```
ai_assistant/
│
├── core/
│   ├── ai_engine.py          # Ana model (chat motoru)
│   ├── config.py             # Ortak yapılandırma
│   ├── logger.py             # (Opsiyonel) Loglama altyapısı
│
├── modules/
│   ├── text_chat/
│   │   ├── handler.py        # Ana sohbet akışı
│   │   └── __init__.py
│   ├── translator/
│   │   ├── handler.py        # Türkçe-İngilizce çeviri motoru
│   │   └── __init__.py
│   ├── summarizer/           # (Opsiyonel) Özetleme modülü
│   ├── sentiment_analyzer/   # (Opsiyonel) Duygu analizi modülü
│   └── image_captioner/      # (Opsiyonel) Görsel açıklama modülü
│
├── data/
│   └── cache/                # Local Hugging Face modelleri
│
├── run.py                    # Giriş noktası
├── requirements.txt
└── README.md
```

---

## 🚀 Kurulum

### 1️⃣ Gerekli kütüphaneleri yükle:

```bash
pip install -r requirements.txt
```

### 2️⃣ Modelleri indir:

Projede kullanılan modeller:

* `facebook/blenderbot-400M-distill` *(chat motoru)*
* `Helsinki-NLP/opus-mt-tr-en` *(Türkçe → İngilizce çeviri)*
* `Helsinki-NLP/opus-mt-tc-big-en-tr` *(İngilizce → Türkçe çeviri)*

Bu modeller ilk çalıştırmada otomatik olarak `data/cache/` altına kaydedilir.
İstersen Hugging Face üzerinden local olarak da ekleyebilirsin.

### ⚙️ Model Kurulumu

Bu proje **Hugging Face modellerini local cache dizinine indirerek** çalışır.
İlk defa çalıştırmadan önce aşağıdaki komutlarla modelleri indirmeniz önerilir:

```bash
# Hugging Face CLI yüklü değilse:
pip install -U "huggingface_hub[cli]"

# Türkçe → İngilizce çeviri modeli
huggingface-cli download Helsinki-NLP/opus-mt-tr-en --local-dir ./data/cache/opus-mt-tr-en

# İngilizce → Türkçe çeviri modeli
huggingface-cli download Helsinki-NLP/opus-mt-tc-big-en-tr --local-dir ./data/cache/opus-mt-tc-big-en-tr

# Sohbet modeli (AI beyni)
huggingface-cli download facebook/blenderbot-400M-distill --local-dir ./data/cache/models--facebook--blenderbot-400M-distill
```

İndirilen dosyalar `data/cache/` klasöründe saklanır.
Bu işlem yalnızca ilk kurulumda yapılır.
Sonrasında sistem **offline olarak** (internetsiz) çalışabilir ✅

> 💡 Alternatif: Modelleri manuel olarak indirip `data/cache/` dizinine çıkarabilirsiniz.

### 🔐 Not

`data/cache/` klasörü `.gitignore` içindedir,
yani model dosyaları GitHub’a yüklenmez (repo boyutu küçük kalır).
Projeyi klonlayan kullanıcılar yukarıdaki komutlarla modelleri indirebilir.

### 3️⃣ Çalıştır:

```bash
python run.py
```

---

## 💬 Örnek Kullanım

```
👤 Sen: Merhaba  
🤖 AI: Merhaba! Nasılsın?

👤 Sen: Bugün hava çok güzel.  
🤖 AI: Evet, güneşli bir gün, dışarı çıkmak güzel olurdu.
```

---

## 🧠 Teknolojiler

| Teknoloji                   | Açıklama                          |
| --------------------------- | --------------------------------- |
| Python 3.10+                | Projenin temel dili               |
| Transformers (Hugging Face) | Model yükleme ve pipeline sistemi |
| Torch (PyTorch)             | Derin öğrenme altyapısı           |
| SentencePiece               | Tokenizer altyapısı               |
| dotenv                      | Config yönetimi                   |
| Modüler mimari              | Genişletilebilir yapı tasarımı    |

---

## 🧰 Geliştirme Planları

* Personality (karakter/tonlama) sistemi
* Loglama ve hata izleme altyapısı
* Özetleme (summarizer) modülü
* Görsel açıklama (image captioner)
* FastAPI tabanlı web arayüzü

---

## 📜 Lisans

Bu proje MIT lisansı altında yayınlanmıştır.
© 2025 [Sefa Taşdemir](https://github.com/sefatasdemir22)

---

## 🧩 Katkı

Katkıda bulunmak isterseniz:

1. Fork oluşturun
2. Yeni bir dal açın (`feature/yenilik-adi`)
3. Değişikliklerinizi commit edin
4. Pull request gönderin

---

> **Not:** Bu proje, modüler ve genişletilebilir AI asistanı oluşturmak isteyen geliştiriciler için örnek bir mimari sunar.
