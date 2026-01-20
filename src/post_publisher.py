import tweepy
from dotenv import load_dotenv
import os
class PostPublisher:
    def __init__(self):
        load_dotenv()
        # Twitter client oluştur
        self.twitter_client = tweepy.Client(
            consumer_key=os.getenv('TWITTER_API_KEY'),
            consumer_secret=os.getenv('TWITTER_API_SECRET'),
            access_token=os.getenv('TWITTER_ACCESS_TOKEN'),
            access_token_secret=os.getenv('TWITTER_ACCESS_SECRET')
        )
    def post_to_twitter(self, content):
        """Twitter'a tweet at"""
        try:
            response = self.twitter_client.create_tweet(text=content)
            print(f":white_check_mark: Tweet başarıyla gönderildi!")
            print(f"Tweet ID: {response.data['id']}")
            return True
        except Exception as e:
            print(f":x: Tweet gönderilirken hata: {e}")
            return False
# Test
if __name__ == "__main__":
    publisher = PostPublisher()
    test_tweet = ":robot_face: Selam Bu benim ikinci otomatik tweetim! #Python #Automation"
    print(":outbox_tray: Tweet gönderiliyor...")
    publisher.post_to_twitter(test_tweet)


