class Solution:
    def maxSum(self, arr):
        return max(a+b for a,b in zip(arr,arr[1:]))
