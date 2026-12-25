class Solution:
    def sequence(self, n: int) -> int:
        MOD = 10**9 + 7
        total_sum = 0
        current_term_start = 1

        for i in range(1, n + 1):
            term_product = 1
            for j in range(i):
                term_product = (term_product * current_term_start) % MOD
                current_term_start += 1
            total_sum = (total_sum + term_product) % MOD

        return total_sum
