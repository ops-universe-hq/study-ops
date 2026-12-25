from typing import List

class SegmentTree:
    def __init__(self, n: int):
        self.n = n
        self.tree = [0] * (4 * n)

    def build(self, node: int, start: int, end: int, A: List[int]):
        if start == end:
            self.tree[node] = A[start]
            return
        mid = (start + end) // 2
        self.build(2 * node, start, mid, A)
        self.build(2 * node + 1, mid + 1, end, A)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def update(self, node: int, start: int, end: int, idx: int, val: int):
        if start == end:
            self.tree[node] = val
            return
        mid = (start + end) // 2
        if start <= idx <= mid:
            self.update(2 * node, start, mid, idx, val)
        else:
            self.update(2 * node + 1, mid + 1, end, idx, val)
        self.tree[node] = self.tree[2 * node] + self.tree[2 * node + 1]

    def query(self, node: int, start: int, end: int, l: int, r: int) -> int:
        if r < start or end < l:
            return 0
        if l <= start and end <= r:
            return self.tree[node]
        mid = (start + end) // 2
        p1 = self.query(2 * node, start, mid, l, r)
        p2 = self.query(2 * node + 1, mid + 1, end, l, r)
        return p1 + p2

class Solution:
    def minDeletions(self, s: str, queries: List[List[int]]) -> List[int]:
        n = len(s)
        A = [1 if (i > 0 and s[i] == s[i - 1]) else 0 for i in range(n)]

        st = SegmentTree(n)
        if n > 0:
            st.build(1, 0, n - 1, A)

        ans = []
        s_list = list(s)

        for q in queries:
            if q[0] == 1:
                j = q[1]
                if s_list[j] == 'A':
                    s_list[j] = 'B'
                else:
                    s_list[j] = 'A'

                # Check j
                if j > 0:
                    val = 1 if s_list[j] == s_list[j - 1] else 0
                    A[j] = val
                    st.update(1, 0, n - 1, j, val)
                # Check j + 1
                if j + 1 < n:
                    val = 1 if s_list[j + 1] == s_list[j] else 0
                    A[j + 1] = val
                    st.update(1, 0, n - 1, j + 1, val)
            else:
                l, r = q[1], q[2]
                if l == r:
                    ans.append(0)
                else:
                    # Number of violations in s[l+1 ... r]
                    viol = st.query(1, 0, n - 1, l + 1, r)
                    ans.append(viol)

        return ans
