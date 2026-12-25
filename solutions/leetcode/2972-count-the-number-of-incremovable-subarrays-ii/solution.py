from typing import List
import bisect

class Solution:
    def incremovableSubarrayCount(self, nums: List[int]) -> int:
        n = len(nums)

        # Find the longest strictly increasing prefix
        i = 0
        while i + 1 < n and nums[i] < nums[i + 1]:
            i += 1

        # If the whole array is strictly increasing
        if i == n - 1:
            return n * (n + 1) // 2

        # Find the longest strictly increasing suffix
        j = n - 1
        while j > 0 and nums[j - 1] < nums[j]:
            j -= 1

        ans = 0

        # Case 1: Remove prefix nums[0...r] where r >= -1 (r = -1 means removing nothing from prefix)
        # We can pair this with any suffix nums[l...n-1] where l >= j
        # and nums[r] < nums[l] (if r >= 0 and l < n).

        # Suffix starts at index j. Elements are nums[j...n-1].
        # We can also choose to remove the whole suffix, which corresponds to l = n.

        # Let's iterate over all valid prefixes ending at r (from -1 to i)
        # r = -1 means empty prefix.

        for r in range(-1, i + 1):
            if r == -1:
                # We can match with any suffix nums[l...n-1] for l in [j, n]
                ans += (n - j + 1)
            else:
                # r is valid (0 to i). We need nums[l] > nums[r].
                # Find the smallest l >= j such that nums[l] > nums[r].
                # We can use binary search on nums[j...n-1].
                # If no such element exists, we can't keep this suffix unless we drop all of it (l = n).

                # Binary search in nums[j:n]
                idx = bisect.bisect_right(nums, nums[r], lo=j, hi=n)
                # All suffixes starting from idx to n are valid
                # Number of such suffixes is (n - idx + 1)
                ans += (n - idx + 1)

        return ans
