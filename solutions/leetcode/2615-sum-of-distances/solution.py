from typing import List
from collections import defaultdict

class Solution:
    def distance(self, nums: List[int]) -> List[int]:
        pos = defaultdict(list)
        for i, x in enumerate(nums):
            pos[x].append(i)

        arr = [0] * len(nums)
        for x, indices in pos.items():
            n = len(indices)
            if n <= 1:
                continue

            prefix_sums = [0] * (n + 1)
            for i in range(n):
                prefix_sums[i + 1] = prefix_sums[i] + indices[i]

            for i in range(n):
                idx = indices[i]
                left_sum = i * idx - prefix_sums[i]
                right_sum = (prefix_sums[n] - prefix_sums[i + 1]) - (n - 1 - i) * idx
                arr[idx] = left_sum + right_sum

        return arr
