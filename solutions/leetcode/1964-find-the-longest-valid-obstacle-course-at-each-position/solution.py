class Solution:
    def longestObstacleCourseAtEachPosition(self, obstacles):
        from bisect import bisect_right
        tails = []
        ans = []
        for x in obstacles:
            i = bisect_right(tails,x)
            tails[i:i+1] = [x]
            ans.append(i+1)
        return ans
