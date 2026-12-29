class Solution:
    def mostCompetitive(self,nums,k):
        drops=len(nums)-k
        stack=[]
        for x in nums:
            while drops and stack and stack[-1]>x:
                stack.pop()
                drops-=1
            stack.append(x)
        return stack[:k]
