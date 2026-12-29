class Solution:
    def interchangeableRectangles(self, rectangles):
        from math import gcd
        counts = {}
        ans = 0
        for w,h in rectangles:
            g = gcd(w,h)
            key = (w//g,h//g)
            seen = counts.get(key,0)
            ans += seen
            counts[key] = seen+1
        return ans
