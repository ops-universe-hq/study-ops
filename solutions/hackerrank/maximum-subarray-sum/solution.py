import sys
from bisect import bisect_left, bisect_right

class Fenwick:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)
    def add(self, index):
        while index <= self.n:
            self.tree[index] += 1
            index += index & -index
    def prefix(self, index):
        total = 0
        while index:
            total += self.tree[index]
            index -= index & -index
        return total
    def kth(self, order):
        index = 0
        step = 1 << (self.n.bit_length() - 1)
        while step:
            nxt = index + step
            if nxt <= self.n and self.tree[nxt] < order:
                order -= self.tree[nxt]
                index = nxt
            step >>= 1
        return index + 1

def maximum_sum(values, modulus):
    prefixes = []
    current = 0
    for value in values:
        current = (current + value) % modulus
        prefixes.append(current)
    coords = sorted(set(prefixes + [0]))
    bit = Fenwick(len(coords))
    bit.add(bisect_left(coords, 0) + 1)
    seen = 1
    best = 0
    for prefix in prefixes:
        best = max(best, prefix)
        rank = bisect_right(coords, prefix)
        before = bit.prefix(rank)
        if before < seen:
            next_value = coords[bit.kth(before + 1) - 1]
            best = max(best, (prefix - next_value) % modulus)
        bit.add(bisect_left(coords, prefix) + 1)
        seen += 1
    return best

data = list(map(int, sys.stdin.buffer.read().split()))
t = data[0]
index = 1
answers = []
for _ in range(t):
    n, modulus = data[index], data[index + 1]
    index += 2
    values = data[index:index + n]
    index += n
    answers.append(str(maximum_sum(values, modulus)))
print('\n'.join(answers))
