class WordFilter:
    def __init__(self, words):
        self.lookup = {}
        for i,w in enumerate(words):
            for j in range(1,len(w)+1):
                for k in range(len(w)):
                    self.lookup[w[:j],w[k:]] = i

    def f(self, pref, suff):
        return self.lookup.get((pref,suff),-1)
