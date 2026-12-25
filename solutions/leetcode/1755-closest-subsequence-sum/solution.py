class Solution:
    def minAbsDifference(self, nums, goal):
        from bisect import bisect_left
        def sums(a):
            s = [0]
            for x in a:
                s += [v+x for v in s]
            return s
        m = len(nums)//2
        left = sorted(sums(nums[:m]))
        best = abs(goal)
        for x in sums(nums[m:]):
            y = goal-x
            i = bisect_left(left,y)
            if i<len(left):
                best = min(best,left[i]-y)
            if i:
                best = min(best,y-left[i-1])
            if not best:
                break
        return best
