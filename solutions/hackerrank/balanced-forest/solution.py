#!/bin/python3

import math
import os
import random
import re
import sys
from collections import defaultdict
import bisect

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

def balancedForest(c, edges):
    n = len(c)
    adj = defaultdict(list)
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)

    subtree_sum = [0] * (n + 1)
    tin = [0] * (n + 1)
    tout = [0] * (n + 1)
    parent = [0] * (n + 1)
    timer = 0

    # Iterative or recursive DFS for tree traversal to avoid recursion limit issues on large inputs
    # Using stack for DFS to compute subtree sums, tin, tout, and parent

    # First, let's build the tree with node 1 as root using BFS/DFS
    parent[1] = 0
    stack = [1]
    # To do post-order for subtree sums without deep recursion, we can use standard iterative post-order traversal
    # Or since max depth can be up to N, let's use a standard iterative approach:

    order = []
    visited = [False] * (n + 1)
    stack = [(1, False)]
    visited[1] = True

    # We will do an iterative DFS to get the traversal order
    # To compute parent and children properly:
    dfs_stack = [1]
    parent[1] = 0
    order = []

    while dfs_stack:
        u = dfs_stack.pop()
        order.append(u)
        for v in adj[u]:
            if v != parent[u]:
                parent[v] = u
                dfs_stack.append(v)

    # order gives nodes in pre-order. For post-order (bottom-up), we can reverse `order`.
    post_order = order[::-1]

    for i in range(1, n + 1):
        subtree_sum[i] = c[i - 1]

    for u in post_order:
        if parent[u] != 0:
            subtree_sum[parent[u]] += subtree_sum[u]

    # Compute tin and tout
    timer = 0
    stack = [1]
    # Iterative Euler tour / tin-tout computation
    # We can use a simple stack-based approach
    curr_tin = [0] * (n + 1)
    curr_tout = [0] * (n + 1)

    # Re-do a clean iterative DFS for tin/tout
    # State: (node, edge_index)
    stack = [(1, 0)]
    timer = 0
    while stack:
        u, idx = stack[-1]
        if idx == 0:
            timer += 1
            tin[u] = timer
        if idx < len(adj[u]):
            v = adj[u][idx]
            stack[-1] = (u, idx + 1)
            if v != parent[u]:
                stack.append((v, 0))
        else:
            tout[u] = timer
            stack.pop()

    total_sum = subtree_sum[1]

    # Store nodes by their subtree sums along with their tin values for range queries
    sum_indices = defaultdict(list)
    for i in range(1, n + 1):
        sum_indices[subtree_sum[i]].append(tin[i])

    for s in sum_indices:
        sum_indices[s].sort()

    def count_in_range(lst, l, r):
        # returns count of elements in lst that are within [l, r]
        left_idx = bisect.bisect_left(lst, l)
        right_idx = bisect.bisect_right(lst, r)
        return right_idx - left_idx

    min_val = float('inf')

    for i in range(1, n + 1):
        s_i = subtree_sum[i]

        # Case A1: Disjoint subtrees of sum s_i and s_i, and total_sum - 2*s_i (or similar)
        if total_sum <= 3 * s_i:
            total_count = len(sum_indices[s_i])
            inside_count = count_in_range(sum_indices[s_i], tin[i], tout[i])
            if total_count - inside_count > 0:
                min_val = min(min_val, 3 * s_i - total_sum)

        target2 = total_sum - 2 * s_i
        if target2 > 0 and target2 in sum_indices:
            total_count = len(sum_indices[target2])
            inside_count = count_in_range(sum_indices[target2], tin[i], tout[i])
            if total_count - inside_count > 0:
                if s_i > target2:
                    min_val = min(min_val, s_i - target2)

        # Case B: Ancestor j of i
        curr = parent[i]
        while curr != 0:
            s_j = subtree_sum[curr]

            # 1. S_j = 2 * S_i
            if s_j == 2 * s_i:
                third = total_sum - s_j
                cost = 3 * s_i - total_sum
                if cost > 0:
                    min_val = min(min_val, cost)

            # 2. S_i = total_sum - S_j
            if s_i == total_sum - s_j:
                cost = 2 * s_i - s_j
                if cost > 0:
                    min_val = min(min_val, cost)

            # 3. 2 * S_j - S_i = total_sum
            if 2 * s_j - s_i == total_sum:
                cost = s_j - 2 * s_i
                if cost > 0:
                    min_val = min(min_val, cost)

            curr = parent[curr]

    return min_val if min_val != float('inf') else -1

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    q = int(input().strip())

    for q_itr in range(q):
        n = int(input().strip())

        c = list(map(int, input().rstrip().split()))

        edges = []

        for _ in range(n - 1):
            edges.append(list(map(int, input().rstrip().split())))

        result = balancedForest(c, edges)

        fptr.write(str(result) + '\n')

    fptr.close()
