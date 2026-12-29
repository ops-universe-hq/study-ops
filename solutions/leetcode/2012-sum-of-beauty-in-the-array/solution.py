class Solution:
    def sumOfBeauties(self, nums):
        suffix = nums[:]
        for i in range(len(nums)-2,-1,-1):
            suffix[i] = min(suffix[i+1],nums[i])
        left = nums[0]
        score = 0
        for i in range(1,len(nums)-1):
            if left < nums[i] < suffix[i+1]:
                score += 2
            elif nums[i-1] < nums[i] < nums[i+1]:
                score += 1
            left = max(left,nums[i])
        return score
