class MagicDictionary:
    def __init__(self):
        self.words={}
    def buildDict(self,dictionary):
        for word in dictionary:
            self.words.setdefault(len(word),[]).append(word)
    def search(self,searchWord):
        for w in self.words.get(len(searchWord),[]):
            if sum(x!=y for x,y in zip(w,searchWord))==1: return True
        return False
