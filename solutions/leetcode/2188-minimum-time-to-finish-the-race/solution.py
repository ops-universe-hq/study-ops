class Solution:
    def minimumFinishTime(self, tires: list[list[int]], changeTime: int, numLaps: int) -> int:
        MAX_LAPS = 18
        min_cost = [float('inf')] * (MAX_LAPS + 1)

        for f, r in tires:
            cost = 0
            current_lap_time = f
            for x in range(1, MAX_LAPS + 1):
                cost += current_lap_time
                if cost < min_cost[x]:
                    min_cost[x] = cost
                if current_lap_time > changeTime + f:
                    break
                current_lap_time *= r

        dp = [float('inf')] * (numLaps + 1)
        dp[0] = 0

        for i in range(1, numLaps + 1):
            limit = min(i, MAX_LAPS)
            min_val = float('inf')
            # Optimize the inner loop lookup
            for x in range(1, limit + 1):
                val = min_cost[x] + dp[i - x] + (changeTime if i - x > 0 else 0)
                if val < min_val:
                    min_val = val
            dp[i] = min_val

        return dp[numLaps]
