class Solution:
    def find132pattern(self,nums):
        stack=[]
        mid=-float('inf')
        for x in reversed(nums):
            if x<mid: return True
            while stack and stack[-1]<x: mid=stack.pop()
            stack.append(x)
        return False
