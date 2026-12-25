class Solution:
    def kConcatenationMaxSum(self, arr: list[int], k: int) -> int:
        MOD = 10**9 + 7

        def kadane(nums):
            max_so_far = 0
            current_max = 0
            for x in nums:
                current_max = max(0, current_max + x)
                max_so_far = max(max_so_far, current_max)
            return max_so_far

        total_sum = sum(arr)

        if k == 1:
            return kadane(arr) % MOD

        max_two = kadane(arr + arr)

        if total_sum <= 0:
            return max_two % MOD
        else:
            return (max_two + (k - 2) * total_sum) % MOD
