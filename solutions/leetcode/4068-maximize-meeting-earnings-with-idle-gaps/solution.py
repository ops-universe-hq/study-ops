class Solution:
    def maxEarnings(self,meetings):
        q=[]
        ans=best=-inf
        for s,e,v in sorted(meetings):
            while q and q[0][0]<=s:
                best=max(best,heappop(q)[1])
            cur=v+max(0,best+s)
            ans=max(ans,cur)
            heappush(q,(e,cur-e))
        return ans
