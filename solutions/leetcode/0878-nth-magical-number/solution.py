import math

class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:
        MOD = 10**9 + 7
        lcm = (a * b) // math.gcd(a, b)

        def count(x):
            return x // a + x // b - x // lcm

        low = min(a, b)
        high = n * min(a, b)
        ans = high

        while low <= high:
            mid = (low + high) // 2
            if count(mid) >= n:
                ans = mid
                high = mid - 1
            else:
                low = mid + 1

        return ans % MOD
