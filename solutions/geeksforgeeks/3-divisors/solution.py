import bisect

class Solution:
    def threeDivisors(self, queries: list[int]) -> list[int]:
        max_q = max(queries)
        limit = int(max_q**0.5) + 1

        is_prime = [True] * (limit + 1)
        is_prime[0] = is_prime[1] = False
        for p in range(2, int(limit**0.5) + 1):
            if is_prime[p]:
                for i in range(p * p, limit + 1, p):
                    is_prime[i] = False

        primes = [p for p, val in enumerate(is_prime) if val]
        squares = [p * p for p in primes]

        return [bisect.bisect_right(squares, q) for q in queries]
