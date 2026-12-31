class Solution:
    def radixSort(self, arr):
        p = 1
        limit = max(arr)
        while p<=limit:
            bins = [[] for _ in range(10)]
            for x in arr:
                bins[x//p%10].append(x)
            arr[:] = [x for b in bins for x in b]
            p *= 10
        return arr
