import requests
from dotenv import load_dotenv
import os
import webbrowser
from urllib.parse import urlencode
load_dotenv()
class LinkedInAuth:
    def __init__(self):
        self.client_id = os.getenv('LINKEDIN_CLIENT_ID')
        self.client_secret = os.getenv('LINKEDIN_CLIENT_SECRET')
        self.redirect_uri = 'http://localhost:5000/linkedin/callback'
        self.scope = 'openid profile w_member_social email'
    def get_authorization_url(self):
        """OAuth yetkilendirme URL'i oluştur"""
        params = {
            'response_type': 'code',
            'client_id': self.client_id,
            'redirect_uri': self.redirect_uri,
            'scope': self.scope
        }
        auth_url = f"https://www.linkedin.com/oauth/v2/authorization?{urlencode(params)}"
        return auth_url
    def get_access_token(self, auth_code):
        """Yetkilendirme kodunu access token'a çevir"""
        url = 'https://www.linkedin.com/oauth/v2/accessToken'
        data = {
            'grant_type': 'authorization_code',
            'code': auth_code,
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'redirect_uri': self.redirect_uri
        }
        response = requests.post(url, data=data)
        if response.status_code == 200:
            return response.json()['access_token']
        else:
            print(f":x: Hata: {response.text}")
            return None
if __name__ == "__main__":
    print(":mag: LinkedIn API Anahtarları Kontrol Ediliyor...")
    auth = LinkedInAuth()
    print(f"Client ID var mı: {auth.client_id is not None}")
    print(f"Client Secret var mı: {auth.client_secret is not None}")
    if auth.client_id and auth.client_secret:
        print("\n:white_check_mark: LinkedIn API anahtarları bulundu!")
        print("\n:clipboard: LinkedIn bağlantısı için OAuth flow gerekiyor.")
        print("Bu adımı daha sonra tamamlayacağız.")
    else:
        print("\n:x: LinkedIn API anahtarları eksik!")
        print(":bulb: .env dosyasını kontrol edin.")