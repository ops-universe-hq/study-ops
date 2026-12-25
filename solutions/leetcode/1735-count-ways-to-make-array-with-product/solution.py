class Solution:
    def waysToFillArray(self, queries):
        from math import comb
        ans = []
        for n,k in queries:
            p = 2
            ways = 1
            while p*p<=k:
                e = 0
                while k%p==0:
                    k //= p
                    e += 1
                ways *= comb(n+e-1,e)
                p += 1
            if k>1:
                ways *= n
            ans.append(ways%1000000007)
        return ans
