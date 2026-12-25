class Solution:
    def checkValidString(self,s):
        lo=hi=0
        for c in s:
            lo=max(0,lo+(1 if c=='(' else -1))
            hi+=-1 if c==')' else 1
            if hi<0: return False
        return lo==0
