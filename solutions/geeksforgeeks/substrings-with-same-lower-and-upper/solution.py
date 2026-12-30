class Solution:
    def countSubstring(self, s):
        seen = {0:1}
        d = ans = 0
        for c in s:
            d += 1 if c.isupper() else -1
            ans += seen.get(d,0)
            seen[d] = seen.get(d,0)+1
        return ans
