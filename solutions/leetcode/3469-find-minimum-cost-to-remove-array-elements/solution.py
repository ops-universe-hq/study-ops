class Solution:
    def minCost(self, nums):
        dp = {nums[0]:0}
        for i in range(1,len(nums)-1,2):
            a,b = nums[i:i+2]
            nxt = {x:v+max(a,b) for x,v in dp.items()}
            nxt[a] = min(nxt.get(a,float('inf')),min(v+max(x,b) for x,v in dp.items()))
            nxt[b] = min(nxt.get(b,float('inf')),min(v+max(x,a) for x,v in dp.items()))
            dp = nxt
        last = nums[-1] if len(nums)%2==0 else 0
        return min(v+max(x,last) for x,v in dp.items())
