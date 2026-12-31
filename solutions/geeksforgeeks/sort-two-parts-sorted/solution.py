class Solution:
    def mergeTwoParts(self, arr):
        from heapq import merge
        for i in range(1,len(arr)):
            if arr[i]<arr[i-1]:
                arr[:] = list(merge(arr[:i],arr[i:]))
                break
        return arr
