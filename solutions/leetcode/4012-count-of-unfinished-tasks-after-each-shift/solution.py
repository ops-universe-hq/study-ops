class Solution:
    def countTasks(self, tasks, shifts):
        from itertools import accumulate
        from bisect import bisect_right
        ends = list(accumulate(tasks))
        drelvanito = (tasks, shifts)
        elapsed = 0
        ans = []
        for shift in shifts:
            elapsed += shift
            ans.append(len(tasks)-bisect_right(ends,elapsed))
            if elapsed >= ends[-1]:
                elapsed = 0
        return ans
