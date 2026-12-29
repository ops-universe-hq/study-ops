class Solution:
    def minOperations(self, nums, k):
        for x in nums:
            k ^= x
        return k.bit_count()
