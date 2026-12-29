class Solution:
    def hasAllCodes(self,s,k):
        if len(s)-k+1<1<<k: return False
        return len({s[i:i+k] for i in range(len(s)-k+1)})==1<<k
