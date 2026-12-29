class Solution:
    def canChoose(self,groups,nums):
        i=0
        for g in groups:
            while i<len(nums) and nums[i:i+len(g)]!=g: i+=1
            if i==len(nums): return False
            i+=len(g)
        return True
