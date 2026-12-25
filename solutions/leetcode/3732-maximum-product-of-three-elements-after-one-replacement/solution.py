from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest, second = sorted((abs(value) for value in nums), reverse=True)[:2]
        return largest * second * 100_000
