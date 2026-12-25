import bisect

class Solution:
    def maxValue(self, events: list[list[int]], k: int) -> int:
        events.sort(key=lambda x: x[1])
        n = len(events)
        end_days = [e[1] for e in events]

        # dp[i][j] represents max value using up to i-th event and attending at most j events.
        # To optimize space, we can use a list of size k+1 for each event, or binary search with memoization.

        # Let's use recursion with memoization (or tabular DP).
        # Since n <= 10^5 and k * n <= 10^6, standard 2D DP of size n x k might TLE or MLE.
        # But we can sort by start time or end time and use binary search.

        events.sort(key=lambda x: x[0])
        starts = [e[0] for e in events]

        memo = {}

        def dfs(i, count):
            if count == 0 or i == n:
                return 0
            if (i, count) in memo:
                return memo[(i, count)]

            # Option 1: Skip event i
            res = dfs(i + 1, count)

            # Option 2: Attend event i
            # Find next event that starts after events[i][1]
            next_idx = bisect.bisect_right(starts, events[i][1])
            res = max(res, events[i][2] + dfs(next_idx, count - 1))

            memo[(i, count)] = res
            return res

        return dfs(0, k)
