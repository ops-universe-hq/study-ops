from bisect import bisect_left, bisect_right

class RangeModule:
    def __init__(self):
        self.edges = []

    def update(self, left, right, active):
        a = self.edges
        i = bisect_left(a, left)
        j = bisect_right(a, right)
        a[i:j] = [left] * (i % 2 != active) + [right] * (j % 2 != active)

    def addRange(self, left, right):
        self.update(left, right, True)

    def queryRange(self, left, right):
        i = bisect_right(self.edges, left)
        return i % 2 == 1 and self.edges[i] >= right

    def removeRange(self, left, right):
        self.update(left, right, False)
