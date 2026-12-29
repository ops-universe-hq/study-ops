class Solution:
    def stringCount(self, n):
        mod = 1000000007
        total = 0
        for missing,weight in enumerate((1,-2,1)):
            a = 26-missing
            total += weight*(pow(a,n,mod)-pow(a-1,n,mod)-n*pow(a-1,n-1,mod))
        return total%mod
