from functools import lru_cache
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        a=[1]+nums+[1]; n=len(nums)
        @lru_cache(None)
        def dp(l,r):
            if l>r:return 0
            return max(a[l-1]*a[i]*a[r+1]+dp(l,i-1)+dp(i+1,r) for i in range(l,r+1))
        return dp(1,n)
