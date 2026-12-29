class Solution:
    def longestStrChain(self,words):
        d={}
        for w in sorted(words,key=len):
            d[w]=1+max(d.get(w[:i]+w[i+1:],0) for i in range(len(w)))
        return max(d.values())
