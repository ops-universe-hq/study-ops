class Solution:
    def firstUniqueFreq(self, nums):
        from collections import Counter
        freq = Counter(nums)
        counts = Counter(freq.values())
        return next((x for x in nums if counts[freq[x]]==1),-1)
