class Solution:
    def maxFixedPoints(self,nums):
        tails=[]
        for d,x in sorted((i-x,x) for i,x in enumerate(nums) if x<=i):
            j=bisect_left(tails,x)
            if j==len(tails): tails.append(x)
            else: tails[j]=x
        return len(tails)
