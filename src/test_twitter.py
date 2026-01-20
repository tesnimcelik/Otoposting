import tweepy
from dotenv import load_dotenv
import os
# .env dosyasını yükle
load_dotenv()
# API anahtarlarını al
api_key = os.getenv('TWITTER_API_KEY')
api_secret = os.getenv('TWITTER_API_SECRET')
access_token = os.getenv('TWITTER_ACCESS_TOKEN')
access_secret = os.getenv('TWITTER_ACCESS_SECRET')
print(":mag: Anahtarlar kontrol ediliyor...")
print(f"API Key var mı: {api_key is not None}")
print(f"Access Token var mı: {access_token is not None}")
# Twitter'a bağlan
try:
    client = tweepy.Client(
        consumer_key=api_key,
        consumer_secret=api_secret,
        access_token=access_token,
        access_token_secret=access_secret
    )
    # Kendi kullanıcı bilgilerinizi çekin
    me = client.get_me()
    print(f"\n:white_check_mark: Bağlantı başarılı!")
    print(f":bust_in_silhouette: Hoş geldin: @{me.data.username}")
    print(f":memo: İsim: {me.data.name}")
except Exception as e:
    print(f"\n:x: Hata oluştu: {e}")
    print("\n:bulb: Kontrol edin:")
    print("- .env dosyası src klasöründe mi?")
    print("- API anahtarları doğru kopyalandı mı?")