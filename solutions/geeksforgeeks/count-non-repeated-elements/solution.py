class Solution:
    def countNonRepeated(self, arr):
        from collections import Counter
        return sum(v==1 for v in Counter(arr).values())
