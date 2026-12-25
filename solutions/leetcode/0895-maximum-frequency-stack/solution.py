class FreqStack:
    def __init__(self):
        from collections import Counter
        self.count = Counter()
        self.groups = [[]]

    def push(self, val):
        self.count[val] += 1
        f = self.count[val]
        if f==len(self.groups):
            self.groups.append([])
        self.groups[f].append(val)

    def pop(self):
        v = self.groups[-1].pop()
        if not self.groups[-1]:
            self.groups.pop()
        self.count[v] -= 1
        return v
