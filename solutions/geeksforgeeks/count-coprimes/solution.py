import math

class Solution:
    def cntCoprime(self, arr):
        max_val = max(arr)
        count = [0] * (max_val + 1)
        for x in arr:
            count[x] += 1

        freq = [0] * (max_val + 1)
        for i in range(1, max_val + 1):
            for j in range(i, max_val + 1, i):
                freq[i] += count[j]

        mu = [0] * (max_val + 1)
        mu[1] = 1
        primes = []
        is_prime = [True] * (max_val + 1)

        for i in range(2, max_val + 1):
            if is_prime[i]:
                primes.append(i)
                mu[i] = -1
            for p in primes:
                if i * p > max_val:
                    break
                is_prime[i * p] = False
                if i % p == 0:
                    mu[i * p] = 0
                    break
                else:
                    mu[i * p] = -mu[i]

        ans = 0
        for i in range(1, max_val + 1):
            if mu[i] != 0 and freq[i] > 1:
                pairs = freq[i] * (freq[i] - 1) // 2
                ans += mu[i] * pairs

        return ans
