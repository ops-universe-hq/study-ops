class Solution:
    def minimumDistance(self, word):
        def dist(a,b):
            return 0 if a<0 else abs(a//6-b//6)+abs(a%6-b%6)
        dp = {-1:0}
        prev = -1
        for ch in word:
            c = ord(ch)-65
            nxt = {x:v+dist(prev,c) for x,v in dp.items()}
            alt = min(v+dist(x,c) for x,v in dp.items())
            nxt[prev] = min(nxt.get(prev,10000),alt)
            dp,prev = nxt,c
        return min(dp.values())
