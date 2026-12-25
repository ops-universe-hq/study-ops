from functools import lru_cache
class Solution:
    def maxCoins(self, nums: list[int]) -> int:
        a = [1] + nums + [1]
        @lru_cache(None)
        def dp(l, r):
            if l + 1 == r: return 0
            return max(a[l] * a[k] * a[r] + dp(l, k) + dp(k, r) for k in range(l + 1, r))
        return dp(0, len(a) - 1)
