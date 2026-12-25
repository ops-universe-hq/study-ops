from collections import defaultdict
import math

class Solution:
    def maxPoints(self, x: list[int], y: list[int]) -> int:
        n = len(x)
        if n <= 2:
            return n

        max_points = 0

        for i in range(n):
            duplicates = 1
            vertical = 0
            slopes = defaultdict(int)
            current_max = 0

            for j in range(i + 1, n):
                dx = x[j] - x[i]
                dy = y[j] - y[i]

                if dx == 0 and dy == 0:
                    duplicates += 1
                    continue

                if dx == 0:
                    vertical += 1
                else:
                    g = math.gcd(dx, dy)
                    dx //= g
                    dy //= g

                    if dx < 0:
                        dx = -dx
                        dy = -dy
                    elif dx == 0:
                        dy = abs(dy)

                    slopes[(dx, dy)] += 1
                    current_max = max(current_max, slopes[(dx, dy)])

            current_max = max(current_max, vertical)
            max_points = max(max_points, current_max + duplicates)

        return max_points
