class Solution:
    def minimumOperations(self, nums):
        from bisect import bisect_right
        tails = []
        for x in nums:
            i = bisect_right(tails,x)
            if i==len(tails):
                tails.append(x)
            else:
                tails[i] = x
        return len(nums)-len(tails)
