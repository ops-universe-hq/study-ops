import bisect

class Solution:
    def jobScheduling(self, startTime: list[int], endTime: list[int], profit: list[int]) -> int:
        jobs = sorted(zip(startTime, endTime, profit), key=lambda x: x[1])
        n = len(jobs)

        dp_times = [0]
        dp_profits = [0]

        for s, e, p in jobs:
            # Find the latest job that ends before or at the current job's start time
            idx = bisect.bisect_right(dp_times, s) - 1
            max_profit = dp_profits[idx] + p

            # If this profit is greater than the last recorded profit, add it
            if max_profit > dp_profits[-1]:
                dp_times.append(e)
                dp_profits.append(max_profit)

        return dp_profits[-1]
