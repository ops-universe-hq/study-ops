class Solution:
    def sortArray(self, arr):
        n = len(arr)
        for shift in (1,n):
            bins = [[] for _ in arr]
            for x in arr:
                bins[x//shift%n].append(x)
            arr[:] = [x for b in bins for x in b]
        return arr
