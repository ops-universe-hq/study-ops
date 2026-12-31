class Solution:
    def maxCharGap(self, s):
        first = {}
        best = -1
        for i,c in enumerate(s):
            best = max(best,i-first.setdefault(c,i)-1)
        return best
