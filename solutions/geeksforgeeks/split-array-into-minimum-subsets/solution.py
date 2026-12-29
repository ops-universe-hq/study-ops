class Solution:
    def minSubsets(self, arr):
        values = set(arr)
        return sum(x - 1 not in values for x in values)
