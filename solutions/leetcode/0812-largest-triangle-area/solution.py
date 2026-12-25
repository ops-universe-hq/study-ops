class Solution:
    def largestTriangleArea(self, points):
        from itertools import combinations
        return max(abs((c-a)*(f-b)-(e-a)*(d-b)) for (a,b),(c,d),(e,f) in combinations(points,3))/2
