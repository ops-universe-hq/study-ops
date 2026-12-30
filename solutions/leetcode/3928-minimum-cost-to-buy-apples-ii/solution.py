class Solution:
    def minCost(self,n,prices,roads):
        g=[[] for _ in range(2*n)]
        for u,v,c,t in roads:
            g[u].append((v,c))
            g[v].append((u,c))
            g[u+n].append((v+n,c*t))
            g[v+n].append((u+n,c*t))
        for u,x in enumerate(prices): g[u].append((u+n,x))
        ans=[]
        for start in range(n):
            best=prices[start]
            d=[best]*(2*n)
            q=[(0,start)]
            d[start]=0
            while q:
                x,u=heappop(q)
                if x>=best: break
                if d[u]!=x: continue
                for v,c in g[u]:
                    y=x+c
                    if y<d[v]:
                        d[v]=y
                        if v==start+n: best=y
                        else: heappush(q,(y,v))
            ans.append(best)
        return ans
