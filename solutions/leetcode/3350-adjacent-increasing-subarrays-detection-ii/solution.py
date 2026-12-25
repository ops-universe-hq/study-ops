from typing import List

class Solution:
    def maxIncreasingSubarrays(self, nums: List[int]) -> int:
        n = len(nums)
        if n < 2:
            return 0

        left = [1] * n
        for i in range(1, n):
            if nums[i] > nums[i - 1]:
                left[i] = left[i - 1] + 1

        right = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] < nums[i + 1]:
                right[i] = right[i + 1] + 1

        max_k = 0
        for i in range(n - 1):
            k = min(left[i], right[i + 1])
            max_k = max(max_k, k)
            max_k = max(max_k, left[i] // 2)
            max_k = max(max_k, right[i + 1] // 2)

        return max_k
