class Solution:
    def minOperations(self, nums):
        from math import isqrt
        limit = 2*max(nums)+2
        prime = bytearray([1])*(limit+1)
        prime[:2] = bytes(2)
        for i in range(2,isqrt(limit)+1):
            if prime[i]:
                prime[i*i::i] = bytes((limit-i*i)//i+1)
        ans = 0
        for i,x in enumerate(nums):
            while prime[x]==i%2:
                x += 1
                ans += 1
        return ans
