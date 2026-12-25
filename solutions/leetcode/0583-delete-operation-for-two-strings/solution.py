class Solution:
    def minDistance(self,word1,word2):
        d=list(range(len(word2)+1))
        for i,x in enumerate(word1,1):
            r=[i]
            for j,y in enumerate(word2,1):
                r.append(d[j-1] if x==y else 1+min(d[j],r[-1]))
            d=r
        return d[-1]
