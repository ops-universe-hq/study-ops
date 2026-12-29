class DetectSquares:
    def __init__(self):
        from collections import Counter
        self.points = Counter()

    def add(self, point):
        self.points[tuple(point)] += 1

    def count(self, point):
        x,y = point
        total = 0
        for (a,b),freq in self.points.items():
            if a != x and abs(a-x) == abs(b-y):
                total += freq*self.points[a,y]*self.points[x,b]
        return total
