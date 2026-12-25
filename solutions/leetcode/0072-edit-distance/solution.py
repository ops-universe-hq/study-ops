class Solution:
    def minDistance(self,word1,word2):
        d=list(range(len(word2)+1))
        for i,a in enumerate(word1,1):
            r=[i]
            for j,b in enumerate(word2,1):
                r.append(min(d[j]+1,r[-1]+1,d[j-1]+(a!=b)))
            d=r
        return d[-1]
