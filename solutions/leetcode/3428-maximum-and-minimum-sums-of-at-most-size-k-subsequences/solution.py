class Solution:
    def minMaxSums(self, nums, k):
        from math import comb
        mod = 1000000007
        nums.sort()
        ways = 1
        ans = 0
        for i,x in enumerate(nums):
            ans += ways*(x+nums[-1-i])
            ways = (ways*2-comb(i,k-1))%mod
        return ans%mod
