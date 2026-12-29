class Solution:
    def kthLargestNumber(self, nums, k):
        return sorted(nums,key=lambda s:(len(s),s))[-k]
