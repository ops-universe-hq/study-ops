class Solution:
    def interactionCosts(self,n,edges,group):
        g=[[] for _ in group]
        for x,y in edges:
            g[x].append(y)
            g[y].append(x)
        p=[-1]*n
        order=[0]
        for x in order:
            for y in g[x]:
                if y!=p[x]:
                    p[y]=x
                    order.append(y)
        total=Counter(group)
        sub=[{x:1} for x in group]
        ans=0
        for x in order[:0:-1]:
            a=sub[p[x]]
            for k,v in sub[x].items():
                ans+=v*(total[k]-v)
                a[k]=a.get(k,0)+v
            sub[x]=None
        return ans
