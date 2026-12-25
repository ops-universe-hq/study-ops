from typing import List

class Solution:
    def maxBalancedSubsequenceSum(self, nums: List[int]) -> int:
        n = len(nums)
        # Transform the condition: nums[j] - nums[i] >= j - i
        # <=> nums[j] - j >= nums[i] - i
        # Let A[i] = nums[i] - i. We need A[j] >= A[i] for a valid transition, and we want to maximize nums[j].
        # Actually, dp[j] = nums[j] + max(0, max_{A[i] <= A[j]} dp[i])

        transformed = [nums[i] - i for i in range(n)]

        # Coordinate compression on transformed values
        sorted_unique = sorted(list(set(transformed)))

        # Fenwick tree (Binary Indexed Tree) to store max dp values for each transformed value
        bit = [-float('inf')] * (len(sorted_unique) + 1)

        def update(idx, val):
            while idx < len(bit):
                if val > bit[idx]:
                # if needed, but since we map properly, we can just store the max
                    bit[idx] = max(bit[idx], val)
                idx += idx & (-idx)

        def query(idx):
            res = -float('inf')
            while idx > 0:
                res = max(res, bit[idx])
                idx -= idx & (-idx)
            return res

        import bisect

        max_sum = -float('inf')

        for i in range(n):
            val = transformed[i]
            # 1-based index in sorted_unique
            idx = bisect.bisect_right(sorted_unique, val)

            prev_max = query(idx)
            curr_dp = nums[i] + max(0, prev_max)

            max_sum = max(max_sum, curr_dp)
            update(idx, curr_dp)

        return max_sum
