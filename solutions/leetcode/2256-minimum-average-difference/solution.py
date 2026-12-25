class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total=sum(nums);left=0;n=len(nums);best=10**30;ans=0
        for i,x in enumerate(nums):
            left+=x;total-=x
            diff=abs(left//(i+1)-(total//(n-i-1) if i<n-1 else 0))
            if diff<best:best=diff;ans=i
        return ans
