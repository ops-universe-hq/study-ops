class Solution:
    def maxJumps(self, arr: list[int], d: int) -> int:
        n = len(arr)
        sorted_indices = sorted(range(n), key=lambda i: arr[i])
        dp = [1] * n

        for i in sorted_indices:
            # Check left jumps
            for x in range(1, d + 1):
                j = i - x
                if j < 0 or arr[j] >= arr[i]:
                    break
                dp[i] = max(dp[i], 1 + dp[j])

            # Check right jumps
            for x in range(1, d + 1):
                j = i + x
                if j >= n or arr[j] >= arr[i]:
                    break
                dp[i] = max(dp[i], 1 + dp[j])

        return max(dp)
