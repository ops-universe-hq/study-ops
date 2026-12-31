class Solution:
    def getMinimumDays(self, s, p):
        day = [0]*len(s)
        for d,i in enumerate(p,1):
            day[i] = d
        return max((min(day[i-1],day[i]) for i in range(1,len(s)) if s[i]==s[i-1]),default=0)
