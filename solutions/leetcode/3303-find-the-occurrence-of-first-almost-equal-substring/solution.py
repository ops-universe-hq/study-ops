class Solution:
    def minStartingIndex(self, s: str, pattern: str) -> int:
        n, m = len(s), len(pattern)

        def compute_z(string):
            z = [0] * len(string)
            l, r = 0, 0
            for i in range(1, len(string)):
                if i <= r:
                    z[i] = min(r - i + 1, z[i - l])
                while i + z[i] < len(string) and string[z[i]] == string[i + z[i]]:
                    z[i] += 1
                if i + z[i] - 1 > r:
                    l = i
                    r = i + z[i] - 1
            return z

        z1 = compute_z(pattern + s)
        z2 = compute_z(pattern[::-1] + s[::-1])

        for i in range(n - m + 1):
            prefix_len = z1[m + i]
            if prefix_len >= m:
                return i
            suffix_len = z2[n - i]
            if prefix_len + suffix_len >= m - 1:
                return i

        return -1
