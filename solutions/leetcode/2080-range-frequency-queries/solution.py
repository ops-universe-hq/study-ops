from bisect import bisect_left, bisect_right
from collections import defaultdict

class RangeFreqQuery:
    def __init__(self, arr):
        self.pos = defaultdict(list)
        for i, value in enumerate(arr):
            self.pos[value].append(i)

    def query(self, left, right, value):
        indices = self.pos.get(value, ())
        return bisect_right(indices, right) - bisect_left(indices, left)
