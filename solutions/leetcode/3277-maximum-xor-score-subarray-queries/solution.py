class Solution:
    def maximumSubarrayXor(self, nums, queries):
        n = len(nums)
        byleft = [[] for _ in nums]
        for i,(a,b) in enumerate(queries):
            byleft[a].append((b,i))
        ans = [0]*len(queries)
        score = nums[:]
        best = nums[:]
        for i in range(n-1,-1,-1):
            for j in range(i+1,n):
                score[j] ^= score[j-1]
                best[j] = max(best[j],best[j-1],score[j])
            for j,k in byleft[i]:
                ans[k] = best[j]
        return ans
