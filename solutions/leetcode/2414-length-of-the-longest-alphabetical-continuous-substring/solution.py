class Solution:
    def longestContinuousSubstring(self, s):
        best = run = 1
        for a,b in zip(s,s[1:]):
            run = run+1 if ord(b)==ord(a)+1 else 1
            best = max(best,run)
        return best
