# run.py
import sys
import os

# Proje kök dizinini Python path'e ekle
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.append(BASE_DIR)

from modules.text_chat.handler import ChatHandler
from core.config import Config

if __name__ == "__main__":
    print("🚀 AI Assistant başlatılıyor...\n")
    Config.show_config()

    chat = ChatHandler()

    while True:
        user_input = input("\n👤 Sen: ")
        if user_input.lower() in ["exit", "quit", "çık", "q"]:
            print("👋 Görüşürüz!")
            break

        response = chat.handle_message(user_input)
        print("🤖 AI:", response)
