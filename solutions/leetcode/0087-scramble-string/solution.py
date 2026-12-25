from collections import Counter
from functools import lru_cache

class Solution:
    def isScramble(self, s1: str, s2: str) -> bool:
        n = len(s1)
        if Counter(s1) != Counter(s2):
            return False
        @lru_cache(None)
        def solve(i: int, j: int, length: int) -> bool:
            a, b = s1[i:i + length], s2[j:j + length]
            if a == b:
                return True
            if Counter(a) != Counter(b):
                return False
            for cut in range(1, length):
                if solve(i, j, cut) and solve(i + cut, j + cut, length - cut):
                    return True
                if solve(i, j + length - cut, cut) and solve(i + cut, j, length - cut):
                    return True
            return False
        return solve(0, 0, n)
