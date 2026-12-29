class Solution:
    def maximumSum(self, nums):
        best = {}
        ans = -1
        for x in nums:
            key = sum(map(int,str(x)))
            if key in best:
                ans = max(ans,x+best[key])
            best[key] = max(best.get(key,0),x)
        return ans
