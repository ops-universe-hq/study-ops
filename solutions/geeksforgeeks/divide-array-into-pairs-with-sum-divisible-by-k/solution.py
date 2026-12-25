from collections import Counter

class Solution:
    def canPairs(self, arr, k):
        if len(arr) % 2:
            return False
        counts = Counter(x % k for x in arr)
        if counts[0] % 2:
            return False
        for r in range(1, k):
            if counts[r] != counts[(k - r) % k]:
                return False
        return True
