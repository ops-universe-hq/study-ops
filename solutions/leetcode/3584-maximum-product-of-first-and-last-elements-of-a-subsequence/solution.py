from typing import List

class Solution:
    def maximumProduct(self, nums: List[int], m: int) -> int:
        if m == 1:
            return max(x * x for x in nums)

        # We need to choose a subsequence of size m.
        # This means we pick the first element at index i and the last element at index j
        # such that 0 <= i < j < len(nums) and j - i >= m - 1.
        # Effectively, we want to maximize nums[i] * nums[j] subject to j - i >= m - 1.

        n = len(nums)
        k = m - 1  # minimum distance between j and i

        min_so_far = float('inf')
        max_so_far = float('-inf')

        ans = float('-inf')

        # As j goes from k to n-1, i goes from 0 to j-k.
        # So at step j, nums[j-k] becomes available as a potential 'first' element.
        for j in range(k, n):
            avail_idx = j - k
            min_so_far = min(min_so_far, nums[avail_idx])
            max_so_far = max(max_so_far, nums[avail_idx])

            cur = nums[j]
            # The possible products with nums[j] as the last element are:
            # nums[j] * min_so_far and nums[j] * max_so_far
            ans = max(ans, cur * min_so_far, cur * max_so_far)

        return ans
