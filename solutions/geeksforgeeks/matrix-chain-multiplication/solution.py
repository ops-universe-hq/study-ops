class Solution:
    def matrixMultiplication(self, arr):
        n = len(arr) - 1
        dp = [[0] * n for _ in range(n)]
        for length in range(2, n + 1):
            for left in range(n - length + 1):
                right = left + length - 1
                best = float('inf')
                for split in range(left, right):
                    cost = (dp[left][split] + dp[split + 1][right] +
                            arr[left] * arr[split + 1] * arr[right + 1])
                    if cost < best:
                        best = cost
                dp[left][right] = best
        return dp[0][n - 1]
