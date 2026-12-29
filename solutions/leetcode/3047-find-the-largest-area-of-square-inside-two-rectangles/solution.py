class Solution:
    def largestSquareArea(self, bottomLeft, topRight):
        best = 0
        rects = [(a,b,c,d) for (a,b),(c,d) in zip(bottomLeft,topRight)]
        for i,(a,b,c,d) in enumerate(rects):
            for x,y,u,v in rects[:i]:
                side = min(min(c,u)-max(a,x),min(d,v)-max(b,y))
                best = max(best,side)
        return best*best
