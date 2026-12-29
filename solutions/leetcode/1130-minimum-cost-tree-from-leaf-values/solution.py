class Solution:
    def mctFromLeafValues(self,arr):
        stack=[float('inf')]
        ans=0
        for x in arr:
            while stack[-1]<=x:
                v=stack.pop()
                ans+=v*min(x,stack[-1])
            stack.append(x)
        while len(stack)>2:
            v=stack.pop()
            ans+=v*stack[-1]
        return ans
