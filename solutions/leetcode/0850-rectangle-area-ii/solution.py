class Solution:
    def rectangleArea(self, rectangles):
        xs = sorted({x for a,b,c,d in rectangles for x in (a,c)})
        area = 0
        for l,r in zip(xs,xs[1:]):
            end = -1
            for y,z in sorted((b,d) for a,b,c,d in rectangles if a<=l<c):
                area += (r-l)*max(0,z-max(end,y))
                end = max(end,z)
        return area%1000000007
