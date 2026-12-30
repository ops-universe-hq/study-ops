class Solution:
    def minCost(self,m,n,penalty):
        dist=[[inf]*(m*n) for _ in range(2)]
        dist[0][0]=1
        q=[(1,0,0)]
        while q:
            d,p,u=heappop(q)
            if u==m*n-1: return d
            if d!=dist[p][u]: continue
            i,j=divmod(u,n)
            for a,b in ((1,0),(0,1),(-1,0),(0,-1),(0,0)):
                x,y=i+a,j+b
                if not (0<=x<m and 0<=y<n): continue
                v=x*n+y
                w=d+((x+1)*(y+1) if u!=v else 0)
                if a+b!=1-2*p: w+=penalty[i][j]
                if w<dist[1-p][v]:
                    dist[1-p][v]=w
                    heappush(q,(w,1-p,v))
