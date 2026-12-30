class Solution:
    def minimumCost(self, nums, k):
        operations = (sum(nums)-1)//k
        return operations*(operations+1)//2 % 1000000007
