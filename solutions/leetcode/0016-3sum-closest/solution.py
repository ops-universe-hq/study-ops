class Solution:
    def threeSumClosest(self, nums, target):
        nums.sort()
        best=sum(nums[:3])
        for i,x in enumerate(nums):
            l,r=i+1,len(nums)-1
            while l<r:
                s=x+nums[l]+nums[r]
                if abs(s-target)<abs(best-target): best=s
                if s==target: return s
                if s<target: l+=1
                else: r-=1
        return best
