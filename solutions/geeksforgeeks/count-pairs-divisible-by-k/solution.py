class Solution:
    def countKdivPairs(self, arr, k):
        from collections import Counter
        seen = Counter()
        ans = 0
        for x in arr:
            ans += seen[-x%k]
            seen[x%k] += 1
        return ans
