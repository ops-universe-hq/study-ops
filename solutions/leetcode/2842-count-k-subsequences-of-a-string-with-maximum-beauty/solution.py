import math
from collections import Counter

class Solution:
    def countKSubsequencesWithMaxBeauty(self, s: str, k: int) -> int:
        MOD = 10**9 + 7
        counts = Counter(s)
        freqs = list(counts.values())
        freqs.sort(reverse=True)

        if len(freqs) < k:
            return 0

        distinct_freqs = sorted(list(set(freqs)), reverse=True)

        rem_k = k
        ans = 1
        for f in distinct_freqs:
            count_f = freqs.count(f)
            total_available = count_f
            if rem_k >= total_available:
                ans = (ans * pow(f, total_available, MOD)) % MOD
                comb = math.comb(total_available, total_available)
                ans = (ans * comb) % MOD
                rem_k -= total_available
            else:
                ans = (ans * pow(f, rem_k, MOD)) % MOD
                comb = math.comb(total_available, rem_k)
                ans = (ans * comb) % MOD
                rem_k = 0
                break

        return ans if rem_k == 0 else 0
