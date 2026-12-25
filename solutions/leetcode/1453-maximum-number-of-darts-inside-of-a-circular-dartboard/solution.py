class Solution:
    def numPoints(self, darts, r):
        pts = [complex(x,y) for x,y in darts]
        ans = 1
        for a in pts:
            for b in pts:
                d = abs(a-b)
                if not 0<d<=2*r:
                    continue
                h = max(0,r*r-d*d/4)**0.5
                c = (a+b)/2+1j*(a-b)*h/d
                ans = max(ans,sum(abs(p-c)<=r+1e-7 for p in pts))
        return ans
