class Solution:
    def findDuplicates(self, arr):
        from collections import Counter
        return [x for x,n in Counter(arr).items() if n>1] or [-1]
