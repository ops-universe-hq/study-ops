from typing import List
from collections import Counter

class Solution:
    def totalNumbers(self, digits: List[int]) -> int:
        from itertools import permutations

        digit_count = Counter(digits)
        valid_numbers = set()

        for p in permutations(digits, 3):
            if p[0] == 0:
                continue
            if p[2] % 2 != 0:
                continue
            num = p[0] * 100 + p[1] * 10 + p[2]
            valid_numbers.add(num)

        return len(valid_numbers)
