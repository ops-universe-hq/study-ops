class Solution:
    def solveRPS(self, a, b, k):
        from math import lcm
        n,m = len(a),len(b)
        period = lcm(n,m)
        q,r = divmod(k,period)
        ans = [0,0]
        for i in range(min(period,k)):
            x,y = a[i%n],b[i%m]
            if x!=y:
                ans[int(x+y not in ('RS','SP','PR'))] += q+(i<r)
        return ans
