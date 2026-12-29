class Solution:
    def minimumSize(self,nums,maxOperations):
        l,r=1,max(nums)
        while l<r:
            m=(l+r)//2
            if sum((x-1)//m for x in nums)>maxOperations: l=m+1
            else: r=m
        return l
