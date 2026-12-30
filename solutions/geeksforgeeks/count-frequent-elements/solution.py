class Solution:
    def countOccurence(self, arr, k):
        from collections import Counter
        return sum(c*k > len(arr) for c in Counter(arr).values())
