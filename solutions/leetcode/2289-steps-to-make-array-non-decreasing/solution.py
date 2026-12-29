class Solution:
    def totalSteps(self, nums):
        stack = []
        best = 0
        for x in nums:
            steps = 0
            while stack and stack[-1][0]<=x:
                steps = max(steps,stack.pop()[1])
            steps = steps+1 if stack else 0
            best = max(best,steps)
            stack.append((x,steps))
        return best
