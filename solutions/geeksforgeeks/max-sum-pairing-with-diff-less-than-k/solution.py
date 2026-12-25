class Solution:
    def sumDiffPairs(self, arr, k):
        arr.sort()
        n = len(arr)
        max_sum = 0
        i = n - 1
        while i > 0:
            if arr[i] - arr[i - 1] < k:
                max_sum += arr[i] + arr[i - 1]
                i -= 2
            else:
                i -= 1
        return max_sum
