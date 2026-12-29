class Solution:
    def minAbsoluteDifference(self, nums, x):
        from sortedcontainers import SortedList
        values = SortedList()
        best = float('inf')
        for i in range(x,len(nums)):
            values.add(nums[i-x])
            j = values.bisect_left(nums[i])
            if j<len(values):
                best = min(best,values[j]-nums[i])
            if j:
                best = min(best,nums[i]-values[j-1])
        return best
