class Solution:
    def stringPartition(self, s, a, b):
        suffix = [0]*len(s)
        r,p = 0,1
        for i in range(len(s)-1,0,-1):
            r = (r+int(s[i])*p)%b
            suffix[i] = r
            p = p*10%b
        r = 0
        for i in range(1,len(s)):
            r = (10*r+int(s[i-1]))%a
            if not r and not suffix[i]:
                return s[:i]+' '+s[i:]
        return '-1'
