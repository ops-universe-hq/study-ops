from collections import defaultdict, OrderedDict

class LFUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.items = {}
        self.groups = defaultdict(OrderedDict)
        self.low = 0

    def get(self, key):
        if key not in self.items:
            return -1
        value, f = self.items[key]
        del self.groups[f][key]
        if not self.groups[f]:
            del self.groups[f]
            if f == self.low:
                self.low += 1
        self.groups[f+1][key] = None
        self.items[key] = value, f+1
        return value

    def put(self, key, value):
        if not self.capacity:
            return
        if key in self.items:
            self.get(key)
            self.items[key] = value, self.items[key][1]
            return
        if len(self.items) == self.capacity:
            victim, _ = self.groups[self.low].popitem(last=False)
            del self.items[victim]
        self.low = 1
        self.groups[1][key] = None
        self.items[key] = value, 1
