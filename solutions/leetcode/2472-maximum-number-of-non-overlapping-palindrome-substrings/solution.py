class Solution:
    def maxPalindromes(self, s, k):
        start = ans = 0
        for end in range(k, len(s)+1):
            for size in (k,k+1):
                if end-size < start:
                    continue
                part = s[end-size:end]
                if part == part[::-1]:
                    start = end
                    ans += 1
                    break
        return ans
