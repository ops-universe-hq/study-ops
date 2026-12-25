import math

class Solution:
    def left(self, arr: list[int], query: list[list[int]]) -> list[int]:
        n = len(arr)
        # Find the smallest power of 2 >= n
        p = 1
        while p < n:
            p *= 2

        # Segment tree size will be 2 * p
        tree = [0] * (2 * p)

        # Determine the operation at each level of the tree
        # The tree has levels from 0 (root) to some max depth.
        # For a node spanning [l, r], the operator depends on ceil(log2(r - l + 1)).
        # Notice that for standard segment trees built on powers of 2,
        # the operator alternates by depth from the leaves.
        # Let's precompute or determine the operator function based on segment length.

        def get_op(length):
            if length == 1:
                return lambda a, b: a
            # ceil(log2(length))
            # Since length is a power of 2 (except possibly at the very root if n is not a power of 2,
            # but wait, the recursion uses mid = (l+r)//2.
            # Actually, standard segment tree for this problem:
            # The problem builds a binary tree where each node splits in half.
            pass

        # Let's just build the tree iteratively or recursively simulating the exact rules.
        # Since n can be up to standard constraints (let's assume standard GFG constraints, ~10^5),
        # a Segment Tree is appropriate.
        # Let's build the segment tree where each node stores its value and its length.

        # But wait, n might not be a power of 2. The problem says:
        # "split it at mid = (l + r) / 2 into arr[l..mid] and arr[mid+1..r]"
        # This is a standard segment tree structure!

        # Let's build the tree recursively to initialize.
        def build(node, l, r):
            if l == r:
                tree[node] = arr[l]
                return
            mid = (l + r) // 2
            build(2 * node, l, mid)
            build(2 * node + 1, mid + 1, r)

            length = r - l + 1
            k = math.ceil(math.log2(length))
            if k % 2 == 1:
                tree[node] = tree[2 * node] | tree[2 * node + 1]
            else:
                tree[node] = tree[2 * node] ^ tree[2 * node + 1]

        build(1, 0, n - 1)

        def update(node, l, r, idx, val):
            if l == r:
                tree[node] = val
                arr[idx] = val
                return
            mid = (l + r) // 2
            if idx <= mid:
                update(2 * node, l, mid, idx, val)
            else:
                update(2 * node + 1, mid + 1, r, idx, val)

            length = r - l + 1
            k = math.ceil(math.log2(length))
            if k % 2 == 1:
                tree[node] = tree[2 * node] | tree[2 * node + 1]
            else:
                tree[node] = tree[2 * node] ^ tree[2 * node + 1]

        ans = []
        for q in query:
            idx, val = q[0], q[1]
            if idx >= n:
                ans.append(-1)
            else:
                update(1, 0, n - 1, idx, val)
                ans.append(tree[1])

        return ans
