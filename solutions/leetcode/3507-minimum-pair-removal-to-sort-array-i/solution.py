from typing import List

class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        def is_sorted(arr):
            for i in range(len(arr) - 1):
                if arr[i] > arr[i+1]:
                    return False
            return True

        ops = 0
        current = list(nums)

        while not is_sorted(current):
            min_sum = float('inf')
            min_idx = -1

            for i in range(len(current) - 1):
                s = current[i] + current[i+1]
                if s < min_sum:
                    min_sum = s
                    min_idx = i

            current[min_idx:min_idx+2] = [min_sum]
            ops += 1

        return ops
