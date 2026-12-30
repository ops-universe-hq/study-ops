class Solution:
    def maximumSum(self,nums,m,l,r):
        n=len(nums)
        p=list(accumulate(nums,initial=0))
        def solve(fee):
            dp=[(0,0)]*(n+1)
            q=deque()
            best=-10**20
            for i in range(l,n+1):
                j=i-l
                v,c=dp[j]
                item=(v-p[j],c,j)
                while q and q[-1]<=item: q.pop()
                q.append(item)
                if q[0][2]<i-r: q.popleft()
                x,t,_=q[0]
                score=x+p[i]-fee
                if score>best: best=score
                dp[i]=max(dp[i-1],(score,t+1))
            return dp[-1][0],dp[-1][1],best
        v,c,best=solve(0)
        if c<=m: return best
        lo,hi=0,sum(max(0,x) for x in nums)+1
        while hi-lo>1:
            mid=(lo+hi)//2
            if solve(mid)[1]>=m: lo=mid
            else: hi=mid
        return solve(lo)[0]+lo*m
