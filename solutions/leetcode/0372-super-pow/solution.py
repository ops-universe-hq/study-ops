class Solution:
    def superPow(self,a,b):
        ans=1
        for d in b: ans=pow(ans,10,1337)*pow(a,d,1337)%1337
        return ans
