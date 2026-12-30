class Solution:
    def maxTotalValue(self,nums,k):
        n=len(nums)
        lo,hi=[nums],[nums]
        size=1
        while size*2<=n:
            lo.append(list(map(min,lo[-1],lo[-1][size:])))
            hi.append(list(map(max,hi[-1],hi[-1][size:])))
            size*=2
        def value(i,j):
            t=(j-i+1).bit_length()-1
            r=j+1-(1<<t)
            return min(lo[t][i],lo[t][r])-max(hi[t][i],hi[t][r])
        q=[(value(i,n-1),i,n-1) for i in range(n)]
        heapify(q)
        ans=0
        for _ in range(k):
            v,i,j=heappop(q)
            ans-=v
            if i<j: heappush(q,(value(i,j-1),i,j-1))
        return ans
