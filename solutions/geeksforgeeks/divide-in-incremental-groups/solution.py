import sys

class Solution:
    def countWaystoDivide(self, n: int, k: int) -> int:
        memo = {}

        def dp(rem_n, rem_k, min_val):
            if rem_k == 0:
                return 1 if rem_n == 0 else 0
            if rem_n < rem_k * min_val:
                return 0

            state = (rem_n, rem_k, min_val)
            if state in memo:
                return memo[state]

            ways = 0
            for i in range(min_val, rem_n // rem_k + 1):
                ways += dp(rem_n - i, rem_k - 1, i)

            memo[state] = ways
            return ways

        return dp(n, k, 1)
