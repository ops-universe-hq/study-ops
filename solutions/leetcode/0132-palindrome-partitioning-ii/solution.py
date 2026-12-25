class Solution:
    def minCut(self, s: str) -> int:
        n = len(s)
        cuts = list(range(n))
        for center in range(n):
            for left, right in ((center, center), (center, center + 1)):
                while left >= 0 and right < n and s[left] == s[right]:
                    cuts[right] = min(cuts[right], 0 if left == 0 else cuts[left - 1] + 1)
                    left -= 1
                    right += 1
        return cuts[-1]
