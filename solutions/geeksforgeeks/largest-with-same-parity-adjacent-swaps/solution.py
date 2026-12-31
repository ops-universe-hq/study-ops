class Solution:
    def lexicographicallyLargest(self, arr):
        from itertools import groupby
        return [x for _,g in groupby(arr,key=lambda v:v%2) for x in sorted(g,reverse=True)]
