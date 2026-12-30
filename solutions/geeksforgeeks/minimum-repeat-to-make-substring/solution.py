class Solution:
    def minRepeats(self, s1, s2):
        k = (len(s2)+len(s1)-1)//len(s1)
        s = s1*k
        if s2 in s:
            return k
        return k+1 if s2 in s+s1 else -1
