class Codec:
    def __init__(self):
        self.urls={}
    def encode(self,longUrl):
        key='http://tinyurl.com/'+str(len(self.urls))
        self.urls[key]=longUrl
        return key
    def decode(self,shortUrl):
        return self.urls[shortUrl]
