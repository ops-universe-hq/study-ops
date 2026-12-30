class Solution:
    def countSuffix(self, nums, target):
        from collections import Counter
        if Counter(nums) != Counter(target):
            return 0
        first = 0
        last = len(nums)-1
        for i in range(len(nums)):
            if i and target[i] > target[i-1]:
                first = i
            if nums[i] != target[i]:
                last = min(last,i)
        return max(0,last-first+1)
