class Solution:
    def canEat(self,candiesCount,queries):
        from itertools import accumulate
        p=[0]+list(accumulate(candiesCount))
        return [d<p[i+1] and (d+1)*cap>p[i] for i,d,cap in queries]
