class Solution:
    def scoreDifference(self, nums):
        sign = 1
        score = 0
        for i,x in enumerate(nums,1):
            if x%2:
                sign *= -1
            if i%6==0:
                sign *= -1
            score += sign*x
        return score
