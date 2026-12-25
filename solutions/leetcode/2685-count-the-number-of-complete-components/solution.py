class Solution:
    def countCompleteComponents(self, n, edges):
        g=[[] for _ in range(n)]
        for a,b in edges:
            g[a].append(b)
            g[b].append(a)
        seen=set()
        ans=0
        for i in range(n):
            if i in seen: continue
            stack=[i]
            seen.add(i)
            degree=k=0
            while stack:
                u=stack.pop()
                k+=1
                degree+=len(g[u])
                for v in g[u]:
                    if v not in seen:
                        seen.add(v)
                        stack.append(v)
            ans+=degree==k*(k-1)
        return ans
