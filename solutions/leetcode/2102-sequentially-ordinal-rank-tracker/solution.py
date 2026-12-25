class SORTracker:
    def __init__(self):
        from sortedcontainers import SortedList
        self.ranks = SortedList()
        self.i = 0

    def add(self, name, score):
        self.ranks.add((-score,name))

    def get(self):
        self.i += 1
        return self.ranks[self.i-1][1]
