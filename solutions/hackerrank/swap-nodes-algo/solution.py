#!/bin/python3

import os
import sys

# Increase recursion depth just in case, though for n <= 1024 it's fine.
sys.setrecursionlimit(2000)

def swapNodes(indexes, queries):
    n = len(indexes)

    # Build tree structure: nodes are 1-indexed.
    # children[i] = [left_child, right_child]
    children = [[0, 0]] + indexes

    # Find depths of all nodes using BFS
    depths = [0] * (n + 1)
    # Store nodes by depth for easy swapping
    nodes_at_depth = {}

    queue = [(1, 1)] # (node_id, depth)
    depths[1] = 1
    nodes_at_depth[1] = [1]

    # We can use a standard BFS queue
    head = 0
    q = [(1, 1)]
    while head < len(q):
        curr, d = q[head]
        head += 1

        left, right = children[curr]
        if left != -1:
            depths[left] = d + 1
            if d + 1 not in nodes_at_depth:
                nodes_at_depth[d + 1] = []
            nodes_at_depth[d + 1].append(left)
            q.append((left, d + 1))
        if right != -1:
            depths[right] = d + 1
            if d + 1 not in nodes_at_depth:
                nodes_at_depth[d + 1] = []
            nodes_at_depth[d + 1].append(right)
            q.append((right, d + 1))

    max_depth = max(depths)

    def in_order(node, result):
        if node == -1:
            return
        stack = []
        curr = node
        while stack or curr != -1:
            while curr != -1:
                stack.append(curr)
                curr = children[curr][0]
            curr = stack.pop()
            result.append(curr)
            curr = children[curr][1]

    ans = []
    for k in queries:
        # Swap for all depths h that are multiples of k
        h = k
        while h <= max_depth:
            if h in nodes_at_depth:
                for node in nodes_at_depth[h]:
                    children[node][0], children[node][1] = children[node][1], children[node][0]
            h += k

        res = []
        in_order(1, res)
        ans.append(res)

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    indexes = []

    for _ in range(n):
        indexes.append(list(map(int, input().rstrip().split())))

    queries_count = int(input().strip())

    queries = []

    for _ in range(queries_count):
        queries_item = int(input().strip())
        queries.append(queries_item)

    result = swapNodes(indexes, queries)

    fptr.write('\n'.join([' '.join(map(str, x)) for x in result]))
    fptr.write('\n')

    fptr.close()
