class Solution:
    def maxRevenue(self, positions, revenue, gap, boost):
        from bisect import bisect_left, bisect_right
        n = len(positions)
        left = [0]*(n+1)
        right = [0]*(n+1)
        for i,x in enumerate(positions):
            left[i+1] = max(left[i],revenue[i]+left[bisect_right(positions,x-gap)])
        for i in reversed(range(n)):
            right[i] = max(right[i+1],revenue[i]+right[bisect_left(positions,positions[i]+gap)])
        ans = left[n]
        for i,x in enumerate(positions):
            ans = max(ans,left[bisect_right(positions,x-2*gap)]+boost*revenue[i]+right[bisect_left(positions,x+2*gap)])
        return ans
