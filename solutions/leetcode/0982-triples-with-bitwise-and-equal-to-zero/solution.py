class Solution:
    def countTriplets(self, nums):
        from collections import Counter
        pairs = Counter(a&b for a in nums for b in nums)
        ans = 0
        for c in nums:
            mask = 65535^c
            sub = mask
            while sub:
                ans += pairs[sub]
                sub = (sub-1)&mask
            ans += pairs[0]
        return ans
