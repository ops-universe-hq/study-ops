class Solution:
    def sortArray(self,nums,pre,cost):
        src=bytes(nums)
        dst=bytes(range(len(nums)))
        moves=list(zip(pre,cost))
        dist={src:0}
        q=[(0,src)]
        while q:
            d,u=heappop(q)
            if u==dst: return d
            if dist[u]!=d: continue
            for k,c in moves:
                v=u[k-1::-1]+u[k:]
                if d+c<dist.get(v,inf):
                    dist[v]=d+c
                    heappush(q,(d+c,v))
        return -1
