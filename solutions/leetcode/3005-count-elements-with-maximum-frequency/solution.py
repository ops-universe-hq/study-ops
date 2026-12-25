from collections import Counter
from typing import List

class Solution:
    def maxFrequencyElements(self, nums: List[int]) -> int:
        counts = Counter(nums).values()
        m = max(counts)
        return sum(v for v in counts if v == m)
