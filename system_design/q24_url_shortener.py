# Q24: URL Shortener System
import random, string

class URLShortener:
    def __init__(self):
        self.map = {}

    def shorten(self, url):
        key = ''.join(random.choices(string.ascii_letters+string.digits, k=6))
        self.map[key] = url
        return key

    def retrieve(self, key):
        return self.map.get(key)