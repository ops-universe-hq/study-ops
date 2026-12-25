class Solution:
    def lastSubstring(self, s):
        i,j,k = 0,1,0
        while j+k<len(s):
            if s[i+k]==s[j+k]:
                k += 1
            elif s[i+k]<s[j+k]:
                i = max(i+k+1,j)
                j,k = i+1,0
            else:
                j += k+1
                k = 0
        return s[i:]
