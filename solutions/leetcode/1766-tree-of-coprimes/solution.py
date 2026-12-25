class Solution:
    def getCoprimes(self, nums, edges):
        from math import gcd
        n = len(nums)
        adj = [[] for _ in nums]
        for a,b in edges:
            adj[a].append(b)
            adj[b].append(a)
        vals = set(nums)
        cop = {x:[y for y in vals if gcd(x,y)==1] for x in vals}
        path = {x:[(-1,-1)] for x in vals}
        stack = [(0,-1,0)]
        ans = [-1]*n
        while stack:
            i,p,d = stack.pop()
            x = nums[i]
            if d==-1:
                path[x].pop()
                continue
            ans[i] = max((path[y][-1] for y in cop[x]),default=(-1,-1))[1]
            path[x].append((d,i))
            stack.append((i,p,-1))
            for j in adj[i]:
                if j!=p:
                    stack.append((j,i,d+1))
        return ans
