class Solution:
    def maxPoints(self, points):
        from math import gcd
        best = 1
        for i,(x,y) in enumerate(points):
            counts = {}
            for a,b in points[i+1:]:
                dx,dy = a-x,b-y
                if dx < 0 or (dx == 0 and dy < 0):
                    dx,dy = -dx,-dy
                g = gcd(dx,dy)
                key = dx//g,dy//g
                counts[key] = counts.get(key,1)+1
                best = max(best,counts[key])
        return best
