class Solution:
    def subsequenceSum(self, s):
        mod = 1000000007
        return sum(map(int,s))*pow(2,len(s)-1,mod)%mod
