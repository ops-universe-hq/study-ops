class SmallestInfiniteSet:
    def __init__(self):
        self.next = 1
        self.extra = set()

    def popSmallest(self):
        if self.extra:
            x = min(self.extra)
            self.extra.remove(x)
            return x
        self.next += 1
        return self.next-1

    def addBack(self, num):
        if num<self.next:
            self.extra.add(num)
