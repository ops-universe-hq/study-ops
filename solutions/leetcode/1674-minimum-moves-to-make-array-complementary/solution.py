class Solution:
    def minMoves(self,nums,limit):
        diff=[0]*(2*limit+2)
        for i in range(len(nums)//2):
            a,b=sorted((nums[i],nums[-1-i]))
            diff[2]+=2
            diff[a+1]-=1
            diff[a+b]-=1
            diff[a+b+1]+=1
            diff[b+limit+1]+=1
        from itertools import accumulate
        return min(accumulate(diff[2:-1]))
