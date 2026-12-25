class Solution:
    def createSortedArray(self, instructions):
        from sortedcontainers import SortedList
        s = SortedList()
        ans = 0
        for x in instructions:
            ans += min(s.bisect_left(x),len(s)-s.bisect_right(x))
            s.add(x)
        return ans%1000000007
