class Solution:
    def minTime(self,n,k,m,time,mul):
        if k==1 and n>1: return -1
        full=(1<<n)-1
        groups=[[] for _ in range(full+1)]
        for mask in range(1,full+1):
            b=mask
            while b:
                if b.bit_count()<=k:
                    groups[mask].append((b,max(time[i] for i in range(n) if b>>i&1)))
                b=(b-1)&mask
        dist={(full,0,0):0}
        q=[(0,full,0,0)]
        while q:
            d,left,s,side=heappop(q)
            if not left: return d
            if d!=dist[left,s,side]: continue
            moves=groups[left] if not side else [(1<<i,time[i]) for i in range(n) if not left>>i&1]
            for b,t in moves:
                cost=t*mul[s]
                nxt=(left^b,(s+int(cost))%m,side^1)
                if d+cost<dist.get(nxt,inf):
                    dist[nxt]=d+cost
                    heappush(q,(d+cost,*nxt))
        return -1
