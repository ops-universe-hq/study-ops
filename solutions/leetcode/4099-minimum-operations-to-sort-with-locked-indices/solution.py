class Solution:
    def minOperations(self, nums, locked, k):
        from bisect import bisect_left
        seen = []
        swaps = unlocks = high = 0
        for i,x in enumerate(nums):
            if locked[i] and (x != i+1 or high > i):
                unlocks += 1
                if unlocks > k:
                    return -1
            high = max(high,x)
            j = bisect_left(seen,x)
            swaps += i-j
            seen.insert(j,x)
        return swaps+unlocks
