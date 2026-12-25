class Solution:
    def shortestPalindrome(self, s):
        t=s+'#'+s[::-1]
        p=[0]*len(t)
        for i in range(1,len(t)):
            j=p[i-1]
            while j and t[i]!=t[j]: j=p[j-1]
            p[i]=j+int(t[i]==t[j])
        return s[p[-1]:][::-1]+s
