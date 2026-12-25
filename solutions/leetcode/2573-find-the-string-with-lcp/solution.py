from typing import List

class Solution:
    def findTheString(self, lcp: List[List[int]]) -> str:
        n = len(lcp)
        word = [0] * n
        c = 0
        for i in range(n):
            if word[i] == 0:
                c += 1
                if c > 26:
                    return ""
                for j in range(i, n):
                    if lcp[i][j] > 0:
                        word[j] = c

        s = []
        for x in word:
            if x == 0:
                return ""
            s.append(chr(ord('a') + x - 1))
        ans = "".join(s)

        # Verify the lcp matrix for the generated string
        dp = [[0] * (n + 1) for _ in range(n + 1)]
        for i in range(n - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if ans[i] == ans[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = 0

        for i in range(n):
            for j in range(n):
                if dp[i][j] != lcp[i][j]:
                    return ""

        return ans
