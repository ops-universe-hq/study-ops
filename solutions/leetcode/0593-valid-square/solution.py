class Solution:
    def validSquare(self,p1,p2,p3,p4):
        from itertools import combinations
        pairs=combinations([p1,p2,p3,p4],2)
        d=sorted((a-c)**2+(b-d)**2 for (a,b),(c,d) in pairs)
        return d[0]>0 and d[0]==d[3] and d[4]==d[5]==2*d[0]
