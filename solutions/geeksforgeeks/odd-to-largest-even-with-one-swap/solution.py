class Solution:
    def makeEven(self, s):
        j = -1
        for i,c in enumerate(s):
            if c in '02468':
                j = i
                if c<s[-1]:
                    break
        if j<0:
            return s
        return s[:j]+s[-1]+s[j+1:-1]+s[j]
