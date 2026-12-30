class Solution:
    def shadowPairs(self, nums):
        stack = []
        active = ans = 0
        for x in nums:
            while stack and stack[-1][0] > x:
                active -= stack.pop()[1]
            if stack and stack[-1][0] == x:
                ans += active-stack[-1][1]
                stack[-1][1] += 1
            else:
                ans += active
                stack.append([x,1])
            active += 1
        return ans
