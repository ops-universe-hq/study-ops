class AuthenticationManager:
    def __init__(self,timeToLive):
        self.ttl=timeToLive
        self.exp={}
    def generate(self,tokenId,currentTime):
        self.exp[tokenId]=currentTime+self.ttl
    def renew(self,tokenId,currentTime):
        if self.exp.get(tokenId,0)>currentTime:
            self.generate(tokenId,currentTime)
    def countUnexpiredTokens(self,currentTime):
        return sum(x>currentTime for x in self.exp.values())
