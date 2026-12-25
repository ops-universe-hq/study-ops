import math

class Solution:
    def numberOfWays(self, n: int, x: int, y: int) -> int:
        MOD = 10**9 + 7

        # Precompute factorials and combinations
        max_val = max(n, x)
        fact = [1] * (max_val + 1)
        inv_fact = [1] * (max_val + 1)
        for i in range(1, max_val + 1):
            fact[i] = (fact[i - 1] * i) % MOD

        inv_fact[max_val] = pow(fact[max_val], MOD - 2, MOD)
        for i in range(max_val - 1, -1, -1):
            inv_fact[i] = (inv_fact[i + 1] * (i + 1)) % MOD

        def nCr(n, r):
            if r < 0 or r > n:
                return 0
            return fact[n] * inv_fact[r] % MOD * inv_fact[n - r] % MOD

        # Number of ways to partition n distinct performers into k non-empty stages
        # S(n, k) * k! = sum_{j=0}^k (-1)^{k-j} C(k, j) j^n
        # We need this for all k from 1 to min(n, x)

        total_ways = 0

        for k in range(1, min(n, x) + 1):
            # Ways to choose k stages out of x: C(x, k)
            ways_stages = nCr(x, k)

            # Ways to distribute n labeled performers into k labeled non-empty stages:
            # sum_{j=0}^k (-1)^{k-j} C(k, j) j^n
            distribute = 0
            for j in range(k + 1):
                term = nCr(k, j) * pow(j, n, MOD) % MOD
                if (k - j) % 2 == 1:
                    distribute = (distribute - term + MOD) % MOD
                else:
                    distribute = (distribute + term) % MOD

            # Ways to award scores to k bands: y^k
            scores = pow(y, k, MOD)

            ways_k = ways_stages * distribute % MOD * scores % MOD
            total_ways = (total_ways + ways_k) % MOD

        return total_ways
