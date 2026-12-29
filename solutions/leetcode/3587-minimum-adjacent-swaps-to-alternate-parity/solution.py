class Solution:
    def minSwaps(self, nums):
        odd = [i for i,x in enumerate(nums) if x%2]
        n = len(nums)
        return min((sum(abs(i-2*j-start) for j,i in enumerate(odd)) for start in (0,1) if len(odd)==len(range(start,n,2))),default=-1)
