class Solution:
    def containsNearbyAlmostDuplicate(self, nums, indexDiff, valueDiff):
        from sortedcontainers import SortedList
        window = SortedList()
        for i,x in enumerate(nums):
            j = window.bisect_left(x-valueDiff)
            if j < len(window) and window[j] <= x+valueDiff:
                return True
            window.add(x)
            if i >= indexDiff:
                window.remove(nums[i-indexDiff])
        return False
