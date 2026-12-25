class Solution:
    def bestRotation(self, nums):
        n = len(nums)
        delta = [1]*n
        for i,x in enumerate(nums):
            delta[(i-x+1)%n] -= 1
        best = -n-1
        score = 0
        for i,x in enumerate(delta):
            score += x
            if score>best:
                best = score
                ans = i
        return ans
