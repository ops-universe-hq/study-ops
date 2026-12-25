class Solution:
    def sumOfFlooredPairs(self, nums):
        from collections import Counter
        freq = Counter(nums)
        n = max(nums)
        above = [0]*(n+2)
        for i in range(n,0,-1):
            above[i] = above[i+1]+freq[i]
        ans = 0
        for x,v in freq.items():
            ans += v*sum(above[x::x])
        return ans%1000000007
