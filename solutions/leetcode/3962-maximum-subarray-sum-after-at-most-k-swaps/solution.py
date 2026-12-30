class Solution:
    def maxSum(self,nums,k):
        n=len(nums)
        ans=max(nums)
        if ans<=0: return ans
        if k>=n//2: return sum(x for x in nums if x>0)
        order=sorted(nums)
        for l in range(n):
            outside=order[:]
            rest=outside[n-k:]
            total=0
            for r in range(l,n):
                x=nums[r]
                j=bisect_left(outside,x)
                cut=len(outside)-k
                outside.pop(j)
                if j<cut: insort(rest,x)
                elif cut>0: insort(rest,outside[cut-1])
                total+=rest.pop()
                if total>ans: ans=total
        return ans
