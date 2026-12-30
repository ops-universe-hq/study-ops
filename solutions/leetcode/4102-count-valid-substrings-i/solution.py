class Solution:
    def countValidSubstrings(self, s):
        left = total = 0
        for r in range(len(s)):
            if r>=2 and s[r-2:r+1]=='abc':
                left = r-1
            total += r-left+1
        return total
