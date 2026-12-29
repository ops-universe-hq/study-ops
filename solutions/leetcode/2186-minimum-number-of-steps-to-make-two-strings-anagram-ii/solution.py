class Solution:
    def minSteps(self, s, t):
        from collections import Counter
        diff = Counter(s)
        diff.subtract(t)
        return sum(map(abs,diff.values()))
