class WordDictionary:
    def __init__(self):
        self.root={}
    def addWord(self,word):
        d=self.root
        for c in word: d=d.setdefault(c,{})
        d[None]=True
    def search(self,word):
        def match(d,i):
            if i==len(word): return None in d
            c=word[i]
            if c=='.':
                return any(match(d[k],i+1) for k in d if k is not None)
            return c in d and match(d[c],i+1)
        return match(self.root,0)
