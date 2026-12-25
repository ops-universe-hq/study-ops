class Solution:
    def sortArray(self, nums):
        from collections import Counter
        counts = Counter(nums)
        ans = []
        for v in range(min(nums), max(nums)+1):
            ans.extend([v]*counts[v])
        return ans
