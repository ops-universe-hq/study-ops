class Solution:
    def canMakeEqual(self, nums, k):
        for target in (1,-1):
            carry = 1
            count = 0
            for x in nums[:-1]:
                carry = x*carry*target
                count += carry==-1
            if count<=k and nums[-1]*carry==target:
                return True
        return False
