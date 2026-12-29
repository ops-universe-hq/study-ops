class Solution:
    def findCheapestPrice(self,n,flights,src,dst,k):
        d=[float('inf')]*n
        d[src]=0
        for _ in range(k+1):
            nxt=d[:]
            for u,v,c in flights:
                nxt[v]=min(nxt[v],d[u]+c)
            d=nxt
        return -1 if d[dst]==float('inf') else d[dst]
