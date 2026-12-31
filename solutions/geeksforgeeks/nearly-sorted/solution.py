class Solution:
    def nearlySorted(self, arr, k):
        from heapq import heapify,heapreplace
        h = arr[:k+1]
        heapify(h)
        for i in range(len(h),len(arr)):
            arr[i-len(h)] = heapreplace(h,arr[i])
        arr[-len(h):] = sorted(h)
        return arr
