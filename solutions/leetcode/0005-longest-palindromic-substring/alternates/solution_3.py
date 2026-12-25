class Solution:
    def longestPalindrome(self, s: str) -> str:
        best=(0,1)
        for i in range(len(s)):
            for l,r in ((i,i),(i,i+1)):
                while l>=0 and r<len(s) and s[l]==s[r]:l-=1;r+=1
                if r-l-1>best[1]-best[0]:best=(l+1,r)
        return s[best[0]:best[1]]
