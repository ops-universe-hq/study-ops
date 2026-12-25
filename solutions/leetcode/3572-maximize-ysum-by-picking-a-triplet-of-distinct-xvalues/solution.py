from typing import List
from collections import defaultdict

class Solution:
    def maxSumDistinctTriplet(self, x: List[int], y: List[int]) -> int:
        best_y = defaultdict(list)
        for xi, yi in zip(x, y):
            best_y[xi].append(yi)

        max_y_per_x = []
        for xi, y_list in best_y.items():
            y_list.sort(reverse=True)
            for val in y_list[:3]:
                max_y_per_x.append((val, xi))

        max_y_per_x.sort(key=lambda t: t[0], reverse=True)

        ans = -1
        m = len(max_y_per_x)
        for i in range(m):
            y1, x1 = max_y_per_x[i]
            for j in range(i + 1, m):
                y2, x2 = max_y_per_x[j]
                if x2 == x1:
                    continue
                for k in range(j + 1, m):
                    y3, x3 = max_y_per_x[k]
                    if x3 != x1 and x3 != x2:
                        ans = max(ans, y1 + y2 + y3)
                        break
                break

        return ans
