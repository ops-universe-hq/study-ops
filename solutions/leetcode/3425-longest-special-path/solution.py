class Solution:
    def longestSpecialPath(self, edges, nums):
        g = [[] for _ in nums]
        for a,b,w in edges:
            g[a].append((b,w))
            g[b].append((a,w))
        last = {}
        path = []
        stack = [(0,-1,0,0,False)]
        best = (0,-1)
        while stack:
            i,p,d,l,exit = stack.pop()
            x = nums[i]
            if exit:
                last[x] = l
                path.pop()
                continue
            prev = last.get(x,-1)
            last[x] = len(path)
            path.append(d)
            stack.append((i,p,d,prev,True))
            l = max(l,prev+1)
            best = max(best,(d-path[l],l-len(path)))
            for j,w in g[i]:
                if j!=p:
                    stack.append((j,i,d+w,l,False))
        return [best[0],-best[1]]
