class Solution:
    def subarraysWithKDistinct(self, nums, k):
        from collections import Counter
        def atmost(t):
            counts = Counter()
            i = ans = 0
            for j,x in enumerate(nums):
                counts[x] += 1
                while len(counts)>t:
                    v = nums[i]
                    counts[v] -= 1
                    if not counts[v]:
                        del counts[v]
                    i += 1
                ans += j-i+1
            return ans
        return atmost(k)-atmost(k-1)
