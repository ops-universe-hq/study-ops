class Solution:
    def movesToMakeZigzag(self,nums):
        cost=[0,0]
        a=[float('inf')]+nums+[float('inf')]
        for i,x in enumerate(nums):
            cost[i%2]+=max(0,x-min(a[i],a[i+2])+1)
        return min(cost)
