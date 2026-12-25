from typing import List
class Solution:
    def areaOfMaxDiagonal(self, dimensions: List[List[int]]) -> int:
        best = (-1, 0)
        for l, w in dimensions:
            d = l*l + w*w
            if d > best[0] or (d == best[0] and l*w > best[1]): best = (d, l*w)
        return best[1]
