class Solution:
    def maxKDivisibleComponents(self, n, edges, values, k):
        g = [[] for _ in values]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        order = [(0,-1)]
        for i,p in order:
            for j in g[i]:
                if j!=p:
                    order.append((j,i))
        ans = 0
        for i,p in reversed(order):
            if values[i]%k==0:
                ans += 1
            elif p>=0:
                values[p] += values[i]
        return ans
