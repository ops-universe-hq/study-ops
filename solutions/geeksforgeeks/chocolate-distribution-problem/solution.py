class Solution:
    def findMinDiff(self, arr, m):
        arr.sort()
        return min(arr[i+m-1]-arr[i] for i in range(len(arr)-m+1))
