class Solution:
    def rotateElements(self, nums, k):
        values = [v for v in nums if v>=0]
        if not values:
            return nums
        k %= len(values)
        it = iter(values[k:]+values[:k])
        return [next(it) if x>=0 else x for x in nums]
