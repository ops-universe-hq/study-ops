class Solution:
    def numMovesStones(self,a,b,c):
        a,b,c=sorted([a,b,c])
        span=c-a-2
        low=0 if not span else 1 if min(b-a,c-b)<=2 else 2
        return [low,span]
