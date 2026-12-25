class Solution:
    def countRangeSum(self, nums, lower, upper):
        from sortedcontainers import SortedList
        sums = SortedList([0])
        total = ans = 0
        for x in nums:
            total += x
            ans += sums.bisect_right(total-lower)-sums.bisect_left(total-upper)
            sums.add(total)
        return ans
