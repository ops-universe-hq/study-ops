class Solution:
    def minOperations(self, nums):
        from collections import Counter
        counts = Counter(nums).values()
        return -1 if 1 in counts else sum((n+2)//3 for n in counts)
