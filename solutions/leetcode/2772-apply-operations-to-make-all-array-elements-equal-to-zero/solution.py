class Solution:
    def checkArray(self, nums, k):
        n = len(nums)
        ends = [0]*(n+1)
        active = 0
        for i,x in enumerate(nums):
            active -= ends[i]
            need = x-active
            if need<0 or (need and i+k>n):
                return False
            if need:
                ends[i+k] = need
                active += need
        return True
