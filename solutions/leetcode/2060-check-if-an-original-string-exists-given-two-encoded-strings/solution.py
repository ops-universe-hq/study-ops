class Solution:
    def possiblyEquals(self, s1, s2):
        from functools import cache
        @cache
        def dp(i,j,d):
            if i==len(s1) and j==len(s2):
                return d==0
            if i<len(s1) and s1[i].isdigit():
                x = 0
                while i<len(s1) and s1[i].isdigit():
                    x = x*10+int(s1[i])
                    i += 1
                    if dp(i,j,d+x):
                        return True
                return False
            if j<len(s2) and s2[j].isdigit():
                x = 0
                while j<len(s2) and s2[j].isdigit():
                    x = x*10+int(s2[j])
                    j += 1
                    if dp(i,j,d-x):
                        return True
                return False
            if d>0:
                return j<len(s2) and dp(i,j+1,d-1)
            if d<0:
                return i<len(s1) and dp(i+1,j,d+1)
            return i<len(s1) and j<len(s2) and s1[i]==s2[j] and dp(i+1,j+1,0)
        return dp(0,0,0)
