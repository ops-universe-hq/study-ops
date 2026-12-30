class Solution:
    def sumDecoded(self, nums):
        mod = 1000000007
        total = 0
        for num in nums:
            d,w = divmod(num,10)
            s = str(d)
            total += pow(int(s[:w]),int(s[w:]),mod)
        return total % mod
