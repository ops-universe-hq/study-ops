class BinaryIndexedTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (n + 1)

    def add(self, i, delta):
        i += 1
        while i <= self.n:
            self.tree[i] += delta
            i += i & (-i)

    def query(self, i):
        i += 1
        s = 0
        while i > 0:
            s += self.tree[i]
            i -= i & (-i)
        return s

    def range_query(self, l, r):
        if l == 0:
            return self.query(r)
        return self.query(r) - self.query(l - 1)

class Solution:
    def rangeSumQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        n = len(arr)
        bit = BinaryIndexedTree(n)
        for i, val in enumerate(arr):
            bit.add(i, val)

        result = []
        for q in queries:
            if q[0] == 1:
                l, r = q[1], q[2]
                result.append(bit.range_query(l, r))
            elif q[0] == 2:
                index, value = q[1], q[2]
                old_val = arr[index]
                arr[index] = value
                bit.add(index, value - old_val)

        return result
