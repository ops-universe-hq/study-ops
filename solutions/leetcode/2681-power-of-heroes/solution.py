class Solution:
    def sumOfPower(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        nums.sort()
        ans = 0
        sum_val = 0
        for x in nums:
            power = (x * x % MOD) * (x + sum_val) % MOD
            ans = (ans + power) % MOD
            sum_val = (sum_val * 2 + x) % MOD
        return ans
