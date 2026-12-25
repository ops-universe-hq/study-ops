import collections
import math

class Solution:
    def minAreaFreeRect(self, points: list[list[int]]) -> float:
        pts = set(tuple(p) for p in points)
        n = len(points)
        min_area = float('inf')

        for i in range(n):
            x1, y1 = points[i]
            for j in range(n):
                if i == j: continue
                x2, y2 = points[j]
                for k in range(j + 1, n):
                    if i == k: continue
                    x3, y3 = points[k]

                    # Check if vector (p1, p2) and (p1, p3) are orthogonal
                    # p2 - p1 = (x2-x1, y2-y1)
                    # p3 - p1 = (x3-x1, y3-y1)
                    v1x, v1y = x2 - x1, y2 - y1
                    v2x, v2y = x3 - x1, y3 - y1

                    if v1x * v2x + v1y * v2y == 0:
                        # Find the fourth point
                        x4 = x2 + x3 - x1
                        y4 = y2 + y3 - y1

                        if (x4, y4) in pts:
                            area = math.hypot(v1x, v1y) * math.hypot(v2x, v2y)
                            if area < min_area:
                                min_area = area

        return min_area if min_area != float('inf') else 0.0
