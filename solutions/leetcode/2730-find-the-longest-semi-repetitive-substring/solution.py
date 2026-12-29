class Solution:
    def longestSemiRepetitiveSubstring(self, s):
        left = last = 0
        best = 1
        for i in range(1,len(s)):
            if s[i]==s[i-1]:
                left,last = last,i
            best = max(best,i-left+1)
        return best
