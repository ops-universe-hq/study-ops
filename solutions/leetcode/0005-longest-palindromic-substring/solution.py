class Solution:
    def longestPalindrome(self, s):
        a = b = 0
        for i in range(len(s)):
            for j in (i, i+1):
                l, r = i, j
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    l -= 1
                    r += 1
                if r-l-1 > b-a:
                    a,b = l+1,r
        return s[a:b]
