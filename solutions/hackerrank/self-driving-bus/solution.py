#!/bin/python3

import math
import os
import random
import re
import sys

def solve(tree):
    n = len(tree) + 1
    adj = [[] for _ in range(n + 1)]
    for u, v in tree:
        adj[u].append(v)
        adj[v].append(u)

    class SegTree:
        def __init__(self, n):
            self.n = n
            self.tree = [0] * (4 * n + 1)
            self.count = [0] * (4 * n + 1)
            self.lazy = [0] * (4 * n + 1)
            self.build(1, 1, n)

        def build(self, node, l, r):
            if l == r:
                self.tree[node] = -1
                self.count[node] = 0
                return
            mid = (l + r) // 2
            self.build(2 * node, l, mid)
            self.build(2 * node + 1, mid + 1, r)
            self.push_up(node)

        def push_up(self, node):
            left_node = 2 * node
            right_node = 2 * node + 1
            if self.tree[left_node] > self.tree[right_node]:
                self.tree[node] = self.tree[left_node]
                self.count[node] = self.count[left_node]
            elif self.tree[left_node] < self.tree[right_node]:
                self.tree[node] = self.tree[right_node]
                self.count[node] = self.count[right_node]
            else:
                self.tree[node] = self.tree[left_node]
                self.count[node] = self.count[left_node] + self.count[right_node]

        def apply(self, node, val):
            self.tree[node] += val
            self.lazy[node] += val

        def push_down(self, node):
            if self.lazy[node] != 0:
                self.apply(2 * node, self.lazy[node])
                self.apply(2 * node + 1, self.lazy[node])
                self.lazy[node] = 0

        def update_point(self, node, l, r, idx, val):
            if l == r:
                self.tree[node] = val
                self.count[node] = 1
                return
            self.push_down(node)
            mid = (l + r) // 2
            if idx <= mid:
                self.update_point(2 * node, l, mid, idx, val)
            else:
                self.update_point(2 * node + 1, mid + 1, r, idx, val)
            self.push_up(node)

        def update_range(self, node, l, r, ql, qr, val):
            if ql <= l and r <= qr:
                self.apply(node, val)
                return
            self.push_down(node)
            mid = (l + r) // 2
            if ql <= mid:
                self.update_range(2 * node, l, mid, ql, qr, val)
            if qr > mid:
                self.update_range(2 * node + 1, mid + 1, r, ql, qr, val)
            self.push_up(node)

        def query_count(self, node, l, r, ql, qr, val):
            if ql <= l and r <= qr:
                if self.tree[node] == val:
                    return self.count[node]
                return 0
            self.push_down(node)
            mid = (l + r) // 2
            res = 0
            if ql <= mid:
                res += self.query_count(2 * node, l, mid, ql, qr, val)
            if qr > mid:
                res += self.query_count(2 * node + 1, mid + 1, r, ql, qr, val)
            return res

    st = SegTree(n)
    total_connected = 0

    for R in range(1, n + 1):
        st.update_point(1, 1, n, R, R)
        for v in adj[R]:
            if v < R:
                st.update_range(1, 1, n, 1, v, 1)

        total_connected += st.query_count(1, 1, n, 1, R, R)

    return total_connected

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    tree = []

    for _ in range(n - 1):
        tree.append(list(map(int, input().rstrip().split())))

    result = solve(tree)

    fptr.write(str(result) + '\n')

    fptr.close()
