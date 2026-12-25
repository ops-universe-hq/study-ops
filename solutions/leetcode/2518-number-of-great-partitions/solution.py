class Solution:
    def countPartitions(self, nums: list[int], k: int) -> int:
        MOD = 10**9 + 7

        if sum(nums) < 2 * k:
            return 0

        total_partitions = pow(2, len(nums), MOD)

        # We need to subtract the number of "bad" partitions.
        # A partition is bad if at least one group has a sum strictly less than k.
        # Since sum(nums) >= 2k, both groups cannot be < k simultaneously.
        # Thus, bad partitions are simply those where Group 1 has sum < k
        # (plus symmetric ones, or we can just count partitions where one group has sum < k).
        # Wait, if sum(nums) >= 2k, can both be < k? No, because if A < k and B < k, then A + B < 2k,
        # which contradicts A + B = sum(nums) >= 2k.
        # So the event "Group 1 sum < k" and "Group 2 sum < k" are mutually exclusive.
        # Therefore, Total Bad = (Number of partitions with Group 1 sum < k) + (Number of partitions with Group 2 sum < k).
        # By symmetry, these two counts are equal.
        # So Bad = 2 * (Number of subsets with sum < k).

        dp = [0] * k
        dp[0] = 1

        for x in nums:
            for j in range(k - 1, x - 1, -1):
                dp[j] = (dp[j] + dp[j - x]) % MOD

        sum_subsets_less_than_k = sum(dp) % MOD

        bad_partitions = (2 * sum_subsets_less_than_k) % MOD

        ans = (total_partitions - bad_partitions) % MOD
        return (ans + MOD) % MOD
