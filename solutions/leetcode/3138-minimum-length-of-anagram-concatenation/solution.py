class Solution:
    def minAnagramLength(self, s: str) -> int:
        n = len(s)

        def check(k):
            if n % k != 0:
                return False
            # Count for the first block of length k
            base_count = [0] * 26
            for i in range(k):
                base_count[ord(s[i]) - ord('a')] += 1

            # Check all other blocks
            for i in range(k, n, k):
                curr_count = [0] * 26
                for j in range(k):
                    curr_count[ord(s[i + j]) - ord('a')] += 1
                if curr_count != base_count:
                    return False
            return True

        # Find all divisors of n
        for k in range(1, n + 1):
            if n % k == 0:
                if check(k):
                    return k
        return n
