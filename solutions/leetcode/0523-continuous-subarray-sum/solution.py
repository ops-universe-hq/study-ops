class Solution:
    def checkSubarraySum(self, nums, k):
        first={0:-1}
        r=0
        for i,x in enumerate(nums):
            r=(r+x)%k
            if i-first.setdefault(r,i)>=2:
                return True
        return False
