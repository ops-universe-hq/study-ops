class Solution:
    def countValidStrings(self, n, k):
        mod = 1000000007
        return pow(26,k,mod)*pow(25,n-k,mod)%mod
