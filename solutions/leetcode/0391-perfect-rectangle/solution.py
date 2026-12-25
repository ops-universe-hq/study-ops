class Solution:
    def isRectangleCover(self, rectangles):
        area = 0
        corners = set()
        for a,b,c,d in rectangles:
            area += (c-a)*(d-b)
            corners ^= {(a,b),(a,d),(c,b),(c,d)}
        x,y = min((a,b) for a,b,c,d in rectangles)
        u,v = max((c,d) for a,b,c,d in rectangles)
        return corners == {(x,y),(x,v),(u,y),(u,v)} and area == (u-x)*(v-y)
