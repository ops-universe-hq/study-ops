class Solution:
    def waysToSplit(self, s):
        from collections import Counter
        c = Counter(s)
        del c[s[0]]
        ans = 1
        for v in c.values():
            ans = ans*v%1000000007
        return ans
