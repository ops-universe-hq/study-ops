class Solution:
    def maxFrequency(self, nums, k, numOperations):
        from collections import Counter
        freq = Counter(nums)
        delta = Counter()
        for x,n in freq.items():
            delta[x-k] += n
            delta[x+k+1] -= n
            delta[x] += 0
        active = best = 0
        for x in sorted(delta):
            active += delta[x]
            best = max(best,min(active,freq[x]+numOperations))
        return best
