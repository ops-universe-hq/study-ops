class Solution:
    def isZeroArray(self, nums, queries):
        diff = [0]*(len(nums)+1)
        for a,b in queries:
            diff[a] += 1
            diff[b+1] -= 1
        total = 0
        for i,x in enumerate(nums):
            total += diff[i]
            if total<x:
                return False
        return True
