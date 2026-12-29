class Solution:
    def minDiff(self, arr, k, m, t):
        arr.sort()
        if m>k:
            return -1
        return min((arr[i+k-1]-arr[i] for i in range(len(arr)-k+1) if not m or arr[i+k-m]>=t),default=-1)
