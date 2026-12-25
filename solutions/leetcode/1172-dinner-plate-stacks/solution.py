class DinnerPlates:
    def __init__(self, capacity):
        from sortedcontainers import SortedSet
        self.open = SortedSet()
        self.full = SortedSet()
        self.cap = capacity
        self.stacks = []

    def push(self, val):
        if not self.open:
            self.open.add(len(self.stacks))
            self.stacks.append([])
        i = self.open[0]
        self.stacks[i].append(val)
        self.full.add(i)
        if len(self.stacks[i])==self.cap:
            self.open.remove(i)

    def pop(self):
        return self.popAtStack(self.full[-1]) if self.full else -1

    def popAtStack(self, index):
        if index not in self.full:
            return -1
        ans = self.stacks[index].pop()
        self.open.add(index)
        if not self.stacks[index]:
            self.full.remove(index)
        return ans
