class Solution:
    def knightProbability(self,n,k,row,column):
        from functools import cache
        moves=[(x,y) for x in (-2,-1,1,2) for y in (-2,-1,1,2) if abs(x*y)==2]
        @cache
        def p(i,j,t):
            if not (0<=i<n and 0<=j<n): return 0
            if not t: return 1
            return sum(p(i+x,j+y,t-1) for x,y in moves)/8
        return p(row,column,k)
