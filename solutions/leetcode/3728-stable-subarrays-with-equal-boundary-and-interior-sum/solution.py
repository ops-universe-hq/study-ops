class Solution:
    def countStableSubarrays(self, capacity):
        from collections import Counter
        from itertools import accumulate
        p = list(accumulate(capacity,initial=0))
        counts = Counter()
        ans = 0
        for i in range(2,len(capacity)):
            x = capacity[i-2]
            counts[x,p[i-1]+x] += 1
            ans += counts[capacity[i],p[i]]
        return ans
