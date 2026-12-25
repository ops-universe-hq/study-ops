class Solution:
    def maxGeneticDifference(self, parents, queries):
        n = len(parents)
        children = [[] for _ in parents]
        for i,p in enumerate(parents):
            if p<0:
                root = i
            else:
                children[p].append(i)
        ask = [[] for _ in parents]
        for i,(v,x) in enumerate(queries):
            ask[v].append((i,x))
        ans = [0]*len(queries)
        counts = [0]*(1<<19)
        stack = [(root,1)]
        while stack:
            v,d = stack.pop()
            j = (1<<18)+v
            while j:
                counts[j] += d
                j >>= 1
            if d<0:
                continue
            for i,x in ask[v]:
                j = 1
                for k in range(17,-1,-1):
                    j = 2*j+((x>>k&1)^1)
                    if not counts[j]:
                        j ^= 1
                ans[i] = x^(j-(1<<18))
            stack.append((v,-1))
            stack.extend((u,1) for u in children[v])
        return ans
