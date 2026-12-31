class Solution:
    def countTilings(self, n):
        mod = 1000000007
        def mul(a,b):
            return [[sum(x*y for x,y in zip(row,col))%mod for col in zip(*b)] for row in a]
        a = [[2,0,1],[1,0,0],[0,1,0]]
        v = [[2],[1],[1]]
        while n:
            if n&1:
                v = mul(a,v)
            a = mul(a,a)
            n >>= 1
        return v[2][0]
