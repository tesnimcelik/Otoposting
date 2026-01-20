# main.py

from src.twitter_api import post_to_twitter
import src.scheduler_service

try:
    print("🚀 Sosyal Medya Botu Başlatılıyor...")
    post_to_twitter("Test mesajı")
except Exception as e:
    print(f"Hata oluştu: {e}")
