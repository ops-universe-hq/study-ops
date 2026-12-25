class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False
        left = [-1] * m
        j = 0
        for i, ch in enumerate(s):
            while j < n and t[j] != ch:
                j += 1
            if j == n:
                break
            left[i] = j
            j += 1
        if all(pos >= 0 for pos in left):
            return True
        right = [-1] * m
        j = n - 1
        for i in range(m - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j < 0:
                break
            right[i] = j
            j -= 1
        for i in range(m):
            if i > 0 and left[i - 1] < 0:
                continue
            if i + 1 < m and right[i + 1] < 0:
                continue
            prefix_end = -1 if i == 0 else left[i - 1]
            suffix_start = n if i == m - 1 else right[i + 1]
            if prefix_end + 1 < suffix_start:
                return True
        return False
