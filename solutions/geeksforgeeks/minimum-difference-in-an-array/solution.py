class Solution:
    def minimumDifference(self, arr):
        arr.sort()
        return min(y-x for x,y in zip(arr,arr[1:]))
