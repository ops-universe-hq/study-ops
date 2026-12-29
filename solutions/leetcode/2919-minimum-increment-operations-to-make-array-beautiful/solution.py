class Solution:
    def minIncrementOperations(self, nums, k):
        a = b = c = 0
        for x in nums:
            a,b,c = b,c,min(a,b,c)+max(0,k-x)
        return min(a,b,c)
