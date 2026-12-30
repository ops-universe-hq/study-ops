class Solution:
    def maxValidSplits(self, nums):
        from math import gcd
        from itertools import accumulate
        def score(a):
            prefix = list(accumulate(a,gcd))
            suffix = list(accumulate(reversed(a),gcd))
            return sum(prefix[i] == suffix[-2-i] for i in range(len(a)-1))
        best = score(nums)
        for i in range(len(nums)):
            if best >= len(nums)-2:
                break
            best = max(best,score(nums[:i]+nums[i+1:]))
        return best
