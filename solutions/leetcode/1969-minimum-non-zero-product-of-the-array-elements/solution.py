class Solution:
    def minNonZeroProduct(self, p):
        mod = 10**9+7
        largest = (1<<p)-1
        return largest*pow(largest-1,largest//2,mod)%mod
