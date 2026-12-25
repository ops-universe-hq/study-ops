class Solution:
    def maxSum(self, arr, x):
        n = len(arr)
        max_s = 0
        current_sum = 0
        start = 0

        for end in range(n):
            current_sum += arr[end]
            while current_sum > x and start <= end:
                current_sum -= arr[start]
                start += 1
            if current_sum <= x:
                max_s = max(max_s, current_sum)

        return max_s
