import math

class Solution:
    def numberOfSets(self, n: int, k: int) -> int:
        MOD = 10**9 + 7
        # We need to choose 2*k points out of n + k - 1 points.
        # This is equivalent to C(n + k - 1, 2k).
        total_points = n + k - 1
        choose = 2 * k
        return math.comb(total_points, choose) % MOD
