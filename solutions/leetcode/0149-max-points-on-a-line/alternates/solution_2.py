from collections import defaultdict
from math import gcd
class Solution:
    def maxPoints(self, points: List[List[int]]) -> int:
        best=0
        for i,(x1,y1) in enumerate(points):
            counts=defaultdict(int); dup=1; local=0
            for x2,y2 in points[i+1:]:
                dx=x2-x1; dy=y2-y1
                if dx==0 and dy==0: dup+=1; continue
                g=gcd(dx,dy); dx//=g; dy//=g
                if dx<0: dx=-dx; dy=-dy
                elif dx==0: dy=1
                counts[(dx,dy)]+=1; local=max(local,counts[(dx,dy)])
            best=max(best,local+dup)
        return best
