class Solution:
    def freqSorted(self, arr):
        from collections import Counter
        return [list(t) for t in sorted(Counter(arr).items())]
