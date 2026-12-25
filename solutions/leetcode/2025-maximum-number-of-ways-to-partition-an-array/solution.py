class Solution:
    def waysToPartition(self, nums, k):
        from collections import Counter
        from itertools import accumulate
        total = sum(nums)
        diffs = [2*x-total for x in accumulate(nums[:-1])]
        left,right = Counter(),Counter(diffs)
        ans = right[0]
        for i,x in enumerate(nums):
            d = k-x
            ans = max(ans,left[d]+right[-d])
            if i<len(diffs):
                left[diffs[i]] += 1
                right[diffs[i]] -= 1
        return ans
