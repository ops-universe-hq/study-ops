class Solution:
    def isBleak(self, n: int) -> bool:
        # Optimization: x cannot be less than n - log2(n) roughly,
        # as countSetBits(x) <= log2(x) + 1.
        # A safe lower bound for x is n - 32 (since n is standard integer).
        start = max(1, n - 32)
        for x in range(start, n):
            if x + bin(x).count('1') == n:
                return False
        return True
