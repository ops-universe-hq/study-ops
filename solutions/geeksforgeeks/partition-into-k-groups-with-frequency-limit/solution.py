class Solution:
    def isPossible(self, arr, k):
        from collections import Counter
        return all(v<=2*k for v in Counter(arr).values())
