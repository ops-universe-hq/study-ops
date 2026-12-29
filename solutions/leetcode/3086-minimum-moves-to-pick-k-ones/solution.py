class Solution:
    def minimumMoves(self, nums, k, maxChanges):
        from itertools import accumulate
        pos = [i for i,v in enumerate(nums) if v]
        run = best = 0
        for v in nums:
            run = run+1 if v else 0
            best = min(3,k,max(best,run))
        if k-best<=maxChanges:
            return max(0,best-1)+2*(k-best)
        n = k-maxChanges
        p = list(accumulate(pos,initial=0))
        ans = float('inf')
        for i in range(len(pos)-n+1):
            j = i+n
            cost = p[j]+p[i]-p[i+n//2]-p[j-n//2]
            ans = min(ans,cost)
        return ans+2*maxChanges
