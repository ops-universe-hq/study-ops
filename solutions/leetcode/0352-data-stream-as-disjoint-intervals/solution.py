from sortedcontainers import SortedDict

class SummaryRanges:
    def __init__(self):
        self.ends = SortedDict()

    def addNum(self, value):
        d = self.ends
        i = d.bisect_right(value)
        left = right = value
        if i < len(d) and d.peekitem(i)[0] == value + 1:
            right = d.pop(value + 1)
        if i and d.peekitem(i-1)[1] >= value - 1:
            left, end = d.peekitem(i-1)
            right = max(end, right)
        d[left] = right

    def getIntervals(self):
        return [[a, b] for a, b in self.ends.items()]
