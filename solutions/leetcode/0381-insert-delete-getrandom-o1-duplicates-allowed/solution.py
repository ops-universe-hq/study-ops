from collections import defaultdict
from random import choice

class RandomizedCollection:
    def __init__(self):
        self.a = []
        self.pos = defaultdict(set)

    def insert(self, val):
        new = not self.pos[val]
        self.pos[val].add(len(self.a))
        self.a.append(val)
        return new

    def remove(self, val):
        if not self.pos.get(val):
            return False
        i = self.pos[val].pop()
        last = self.a[-1]
        if i != len(self.a)-1:
            self.a[i] = last
            self.pos[last].remove(len(self.a)-1)
            self.pos[last].add(i)
        self.a.pop()
        if not self.pos[val]:
            del self.pos[val]
        return True

    def getRandom(self):
        return choice(self.a)
