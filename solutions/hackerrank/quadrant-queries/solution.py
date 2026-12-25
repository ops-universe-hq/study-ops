import math
import os
import random
import re
import sys

class SegmentTree:
    def __init__(self, n, p):
        self.n = n
        self.tree = [[0, 0, 0, 0] for _ in range(4 * n)]
        self.lazy_x = [False] * (4 * n)
        self.lazy_y = [False] * (4 * n)
        self.build(1, 1, n, p)

    def get_quad(self, x, y):
        if x > 0 and y > 0: return 0
        if x < 0 and y > 0: return 1
        if x < 0 and y < 0: return 2
        return 3

    def build(self, node, start, end, p):
        if start == end:
            x, y = p[start - 1]
            q = self.get_quad(x, y)
            self.tree[node][q] = 1
            return
        mid = (start + end) // 2
        self.build(2 * node, start, mid, p)
        self.build(2 * node + 1, mid + 1, end, p)
        self.push_up(node)

    def push_up(self, node):
        for i in range(4):
            self.tree[node][i] = self.tree[2 * node][i] + self.tree[2 * node + 1][i]

    def apply_x(self, node):
        # Q0 <-> Q3, Q1 <-> Q2
        self.tree[node][0], self.tree[node][3] = self.tree[node][3], self.tree[node][0]
        self.tree[node][1], self.tree[node][2] = self.tree[node][2], self.tree[node][1]
        self.lazy_x[node] = not self.lazy_x[node]

    def apply_y(self, node):
        # Q0 <-> Q1, Q3 <-> Q2
        self.tree[node][0], self.tree[node][1] = self.tree[node][1], self.tree[node][0]
        self.tree[node][3], self.tree[node][2] = self.tree[node][2], self.tree[node][3]
        self.lazy_y[node] = not self.lazy_y[node]

    def push_down(self, node):
        if self.lazy_x[node]:
            self.apply_x(2 * node)
            self.apply_x(2 * node + 1)
            self.lazy_x[node] = False
        if self.lazy_y[node]:
            self.apply_y(2 * node)
            self.apply_y(2 * node + 1)
            self.lazy_y[node] = False

    def update_x(self, node, start, end, l, r):
        if l <= start and end <= r:
            self.apply_x(node)
            return
        self.push_down(node)
        mid = (start + end) // 2
        if l <= mid:
            self.update_x(2 * node, start, mid, l, r)
        if r > mid:
            self.update_x(2 * node + 1, mid + 1, end, l, r)
        self.push_up(node)

    def update_y(self, node, start, end, l, r):
        if l <= start and end <= r:
            self.apply_y(node)
            return
        self.push_down(node)
        mid = (start + end) // 2
        if l <= mid:
            self.update_y(2 * node, start, mid, l, r)
        if r > mid:
            self.update_y(2 * node + 1, mid + 1, end, l, r)
        self.push_up(node)

    def query(self, node, start, end, l, r):
        if l <= start and end <= r:
            return list(self.tree[node])
        self.push_down(node)
        mid = (start + end) // 2
        res = [0, 0, 0, 0]
        if l <= mid:
            left_res = self.query(2 * node, start, mid, l, r)
            for i in range(4): res[i] += left_res[i]
        if r > mid:
            right_res = self.query(2 * node + 1, mid + 1, end, l, r)
            for i in range(4): res[i] += right_res[i]
        return res

def quadrants(p, queries):
    n = len(p)
    st = SegmentTree(n, p)
    for q_str in queries:
        parts = q_str.split()
        t = parts[0]
        i = int(parts[1])
        j = int(parts[2])
        if t == 'X':
            st.update_x(1, 1, n, i, j)
        elif t == 'Y':
            st.update_y(1, 1, n, i, j)
        elif t == 'C':
            res = st.query(1, 1, n, i, j)
            print(f"{res[0]} {res[1]} {res[2]} {res[3]}")

if __name__ == '__main__':
    n = int(input().strip())

    p = []

    for _ in range(n):
        p.append(list(map(int, input().rstrip().split())))

    q = int(input().strip())

    queries = []

    for _ in range(q):
        queries_item = input()
        queries.append(queries_item)

    quadrants(p, queries)
