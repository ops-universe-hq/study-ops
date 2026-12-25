import math
from functools import lru_cache

class Solution:
    def getProbability(self, balls: list[int]) -> float:
        k = len(balls)
        total_balls = sum(balls)
        n = total_balls // 2

        @lru_cache(None)
        def dp(idx, count1, distinct1, distinct2):
            if idx == k:
                if count1 == n and distinct1 == distinct2:
                    return 1
                return 0

            ways = 0
            for take in range(balls[idx] + 1):
                if count1 + take > n:
                    break
                rem = balls[idx] - take
                # ways to choose 'take' balls of color idx out of balls[idx]
                comb = math.comb(balls[idx], take)

                nd1 = distinct1 + (1 if take > 0 else 0)
                nd2 = distinct2 + (1 if rem > 0 else 0)

                ways += comb * dp(idx + 1, count1 + take, nd1, nd2)
            return ways

        total_ways = math.comb(total_balls, n)
        valid_ways = dp(0, 0, 0, 0)

        return valid_ways / total_ways
