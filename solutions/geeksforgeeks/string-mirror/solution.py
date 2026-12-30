class Solution:
    def stringMirror(self, s):
        k = 1
        while k<len(s) and s[k]<=s[k-1]:
            if k==1 and s[0]==s[1]:
                break
            k += 1
        return s[:k]+s[:k][::-1]
