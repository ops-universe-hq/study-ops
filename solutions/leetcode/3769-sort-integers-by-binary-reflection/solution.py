from typing import List

class Solution:
    def sortByReflection(self, nums: List[int]) -> List[int]:
        def reflection(x: int) -> int:
            b = bin(x)[2:]
            return int(b[::-1], 2)

        return sorted(nums, key=lambda x: (reflection(x), x))
