class Solution:
    def distantSubarrays(self,nums,goal,k):
        from sortedcontainers import SortedList
        if k==0: return len(nums)*(len(nums)+1)//2
        seen=SortedList([0])
        ans=0
        for x in accumulate(nums):
            ans+=seen.bisect_right(x-goal-k)+len(seen)-seen.bisect_left(x-goal+k)
            seen.add(x)
        return ans
