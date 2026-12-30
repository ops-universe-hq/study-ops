class Solution:
    def minInversions(self,words,target):
        def solve(ids,d):
            if len(ids)<=1: return 0
            groups=defaultdict(list)
            ans=0
            for pos,i in enumerate(ids):
                if len(words[i])==d: ans+=pos
                else: groups[words[i][d]].append(i)
            for g in groups.values(): ans+=solve(g,d+1)
            m=len(groups)
            if m<2: return ans
            key={x:i for i,x in enumerate(groups)}
            cnt=[0]*m
            cost=[[0]*m for _ in range(m)]
            for i in ids:
                if len(words[i])==d: continue
                j=key[words[i][d]]
                for t,v in enumerate(cnt): cost[j][t]+=v
                cnt[j]+=1
            dp=[0]*(1<<m)
            for mask in range(1,1<<m):
                best=inf
                bits=mask
                while bits:
                    b=bits&-bits
                    bits-=b
                    rem=mask^b
                    v=dp[rem]
                    row=cost[b.bit_length()-1]
                    while rem:
                        t=rem&-rem
                        rem-=t
                        v+=row[t.bit_length()-1]
                    best=min(best,v)
                dp[mask]=best
            return ans+dp[-1]
        return solve(target,0)
