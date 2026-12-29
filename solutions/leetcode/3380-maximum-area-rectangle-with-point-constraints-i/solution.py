class Solution:
    def maxRectangleArea(self, points):
        pts = set(map(tuple,points))
        best = -1
        for a,b in pts:
            for c,d in pts:
                if a<c and b<d and (a,d) in pts and (c,b) in pts:
                    if sum(a<=x<=c and b<=y<=d for x,y in pts)==4:
                        best = max(best,(c-a)*(d-b))
        return best
