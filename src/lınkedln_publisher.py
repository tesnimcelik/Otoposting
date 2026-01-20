import requests
from dotenv import load_dotenv
import os
class LinkedInPublisher:
    def __init__(self):
        load_dotenv()
        self.access_token = os.getenv('LINKEDIN_ACCESS_TOKEN')
        if not self.access_token:
            print(":x: LinkedIn Access Token bulunamadı!")
            print(":bulb: .env dosyasında LINKEDIN_ACCESS_TOKEN değerini ekleyin")
    def get_user_info(self):
        """Kullanıcı bilgilerini al (Person URN için)"""
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
        response = requests.get(
            'https://api.linkedin.com/v2/userinfo',
            headers=headers
        )
        if response.status_code == 200:
            user_data = response.json()
            return user_data.get('sub')  # Bu Person URN
        else:
            print(f":x: Kullanıcı bilgisi alınamadı: {response.status_code}")
            print(response.text)
            return None
    def post_to_linkedin(self, content):
        """LinkedIn'e post at"""
        if not self.access_token:
            print(":x: Access Token yok!")
            return False
        # Kullanıcı URN'ini al
        person_urn = self.get_user_info()
        if not person_urn:
            return False
        # Post endpoint
        url = 'https://api.linkedin.com/v2/ugcPosts'
        headers = {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json',
            'X-Restli-Protocol-Version': '2.0.0'
        }
        # Post verisi
        post_data = {
            "author": f"urn:li:person:{person_urn}",
            "lifecycleState": "PUBLISHED",
            "specificContent": {
                "com.linkedin.ugc.ShareContent": {
                    "shareCommentary": {
                        "text": content
                    },
                    "shareMediaCategory": "NONE"
                }
            },
            "visibility": {
                "com.linkedin.ugc.MemberNetworkVisibility": "PUBLIC"
            }
        }
        try:
            response = requests.post(url, headers=headers, json=post_data)
            if response.status_code == 201:
                post_id = response.json().get('id')
                print(f":white_check_mark: LinkedIn'e post başarıyla gönderildi!")
                print(f"Post ID: {post_id}")
                return True
            else:
                print(f":x: LinkedIn post hatası: {response.status_code}")
                print(response.text)
                return False
        except Exception as e:
            print(f":x: Hata: {e}")
            return False
# Test
if __name__ == "__main__":
    publisher = LinkedInPublisher()
    test_post = ":large_blue_circle: LinkedIn API'yi test ediyorum! Bu benim ilk otomatik LinkedIn postum. :rocket: #LinkedInAPI #Automation"
    print(":outbox_tray: LinkedIn'e post gönderiliyor...")
    publisher.post_to_linkedin(test_post)