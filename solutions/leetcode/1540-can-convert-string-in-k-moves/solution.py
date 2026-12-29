class Solution:
    def canConvertString(self,s,t,k):
        if len(s)!=len(t): return False
        counts=[0]*26
        for a,b in zip(s,t):
            d=(ord(b)-ord(a))%26
            if d:
                if d+26*counts[d]>k: return False
                counts[d]+=1
        return True
