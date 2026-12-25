class Solution:
    def colorTheGrid(self, m, n):
        from itertools import product
        states = [s for s in product(range(3),repeat=m) if all(a!=b for a,b in zip(s,s[1:]))]
        adj = [[j for j,t in enumerate(states) if all(a!=b for a,b in zip(s,t))] for s in states]
        dp = [1]*len(states)
        for _ in range(n-1):
            dp = [sum(dp[j] for j in row)%1000000007 for row in adj]
        return sum(dp)%1000000007
