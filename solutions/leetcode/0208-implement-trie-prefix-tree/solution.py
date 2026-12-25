class Trie:
    def __init__(self):
        self.root={}
    def insert(self,word):
        d=self.root
        for c in word: d=d.setdefault(c,{})
        d[None]=True
    def find(self,s):
        d=self.root
        for c in s:
            if c not in d: return None
            d=d[c]
        return d
    def search(self,word):
        return None in (self.find(word) or {})
    def startsWith(self,prefix):
        return self.find(prefix) is not None
