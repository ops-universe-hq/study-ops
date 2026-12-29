class Solution:
    def partitionArray(self, nums, k):
        from collections import Counter
        return len(nums)%k==0 and max(Counter(nums).values())<=len(nums)//k
