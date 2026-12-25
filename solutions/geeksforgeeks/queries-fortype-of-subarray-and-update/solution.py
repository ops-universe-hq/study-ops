class Node:
    def __init__(self):
        self.inc_bad = 0
        self.dec_bad = 0
        self.all_equal = True

class SegmentTree:
    def __init__(self, arr):
        self.n = len(arr) - 1 # 1-based indexing for arr, so n is size excluding index 0
        self.arr = arr
        self.tree = [Node() for _ in range(4 * self.n + 1)]
        self.build(1, 1, self.n)

    def merge(self, left_node, right_node, mid, A):
        res = Node()
        res.inc_bad = left_node.inc_bad + right_node.inc_bad
        if A[mid] > A[mid + 1]:
            res.inc_bad += 1

        res.dec_bad = left_node.dec_bad + right_node.dec_bad
        if A[mid] < A[mid + 1]:
            res.dec_bad += 1

        res.all_equal = left_node.all_equal and right_node.all_equal and (A[mid] == A[mid + 1])
        return res

    def build(self, node, start, end):
        if start == end:
            self.tree[node].inc_bad = 0
            self.tree[node].dec_bad = 0
            self.tree[node].all_equal = True
            return
        mid = (start + end) // 2
        self.build(2 * node, start, mid)
        self.build(2 * node + 1, mid + 1, end)
        self.tree[node] = self.merge(self.tree[2 * node], self.tree[2 * node + 1], mid, self.arr)

    def update(self, node, start, end, idx, val):
        if start == end:
            self.arr[idx] = val
            return
        mid = (start + end) // 2
        if start <= idx <= mid:
            self.update(2 * node, start, mid, idx, val)
        else:
            self.update(2 * node + 1, mid + 1, end, idx, val)
        self.tree[node] = self.merge(self.tree[2 * node], self.tree[2 * node + 1], mid, self.arr)

    def query(self, node, start, end, l, r):
        if r < start or end < l:
            dummy = Node()
            dummy.all_equal = True
            return dummy, -1
        if l <= start and end <= r:
            return self.tree[node], start

        mid = (start + end) // 2
        left_node, left_mid = self.query(2 * node, start, mid, l, r)
        right_node, right_mid = self.query(2 * node + 1, mid + 1, end, l, r)

        if left_mid == -1:
            return right_node, right_mid
        if right_mid == -1:
            return left_node, left_mid

        res = Node()
        res.inc_bad = left_node.inc_bad + right_node.inc_bad
        if self.arr[mid] > self.arr[mid + 1]:
            res.inc_bad += 1

        res.dec_bad = left_node.dec_bad + right_node.dec_bad
        if self.arr[mid] < self.arr[mid + 1]:
            res.dec_bad += 1

        res.all_equal = left_node.all_equal and right_node.all_equal and (self.arr[mid] == self.arr[mid + 1])
        return res, left_mid

class Solution:
    def processQueries(self, arr: list[int], queries: list[list[int]]) -> list[int]:
        n = len(arr)
        full_arr = [0] + arr
        seg_tree = SegmentTree(full_arr)

        ans = []
        for q in queries:
            if q[0] == 1:
                idx, val = q[1], q[2]
                seg_tree.update(1, 1, n, idx, val)
            else:
                l, r = q[1], q[2]
                if l == r:
                    ans.append(-1)
                    continue
                node, _ = seg_tree.query(1, 1, n, l, r)
                if node.all_equal:
                    ans.append(-1)
                elif node.inc_bad == 0:
                    ans.append(0)
                elif node.dec_bad == 0:
                    ans.append(1)
                else:
                    ans.append(-1)
        return ans
