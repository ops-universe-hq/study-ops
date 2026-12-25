class Solution:
    def longestPrefix(self, s):
        p=[0]*len(s)
        for i in range(1,len(s)):
            j=p[i-1]
            while j and s[i]!=s[j]: j=p[j-1]
            p[i]=j+int(s[i]==s[j])
        return s[:p[-1]]
