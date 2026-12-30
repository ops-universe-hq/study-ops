class Solution:
    def sumOfNumbers(self,l,r,k):
        mod=10**9+7
        total=sum(range(l,r+1))*pow(r-l+1,k-1,mod)
        return total*(pow(10,k,mod)-1)*pow(9,-1,mod)%mod
