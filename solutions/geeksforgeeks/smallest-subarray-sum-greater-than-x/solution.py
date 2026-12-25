class Solution:
    def smallestSubWithSum(self, arr, x):
        n = len(arr)
        min_len = n + 1
        current_sum = 0
        start = 0

        for end in range(n):
            current_sum += arr[end]

            while current_sum > x:
                min_len = min(min_len, end - start + 1)
                current_sum -= arr[start]
                start += 1

        return min_len if min_len <= n else 0
