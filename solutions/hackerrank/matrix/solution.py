#!/bin/python3

import math
import os
import random
import re
import sys

#
# Complete the 'minTime' function below.
#
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY roads
#  2. INTEGER_ARRAY machines
#

def minTime(roads, machines):
    sys.setrecursionlimit(200000)

    adj = {}
    for u, v, w in roads:
        if u not in adj: adj[u] = []
        if v not in adj: adj[v] = []
        adj[u].append((v, w))
        adj[v].append((u, w))

    has_machine = [False] * (len(roads) + 1)
    for m in machines:
        has_machine[m] = True

    parent = {}
    edge_weight = {}

    # BFS to set up parent pointers and order for bottom-up processing
    # Or just use DFS post-order

    visited = [False] * (len(roads) + 1)

    # We can use iterative post-order or standard DFS with memoization/dp
    # Since it's a tree, let's root at 0.

    stack = [0]
    visited[0] = True
    order = []

    # To avoid recursion limit issues with large trees, we do iterative DFS
    # But standard sys.setrecursionlimit(200000) is usually enough with simple DFS

    # Let's use standard recursive DFS for post-order traversal

    memo_machine = {}
    memo_cost = {}

    # Actually, a Disjoint Set Union (Kruskal's approach) is much faster and doesn't hit recursion limits!
    # Sort edges by weight descending.
    # Use DSU to merge components. If a component has >= 2 machines, we MUST cut the minimum edge in that component.
    # Wait, the standard greedy approach for this problem:
    # Sort edges by weight in descending order.
    # For each edge (u, v, w), find the roots of u and v.
    # If both roots contain machines, we MUST cut this edge (add w to total cost) and merge them such that the new root cannot contain machines? No, wait.
    # Kruskal's with DSU:
    # Sort edges descending.
    # DSU tracks components. Each component stores whether it contains any machine.
    # Wait, if a component has 2 machines, can we just merge?
    # If we process edges heaviest first:
    # If an edge connects two components, and BOTH components contain at least one machine, we MUST cut this edge. We add its weight to the total cost, and we can merge the components, but the new component can still be marked as containing machines (since it now contains at least one machine).
    # Wait, does this always work?
    # Yes! Because we process from heaviest to lightest. If we are about to connect two machine-containing components, the current edge is the *minimum* weight edge on any path between machines in the combined component (since we process descending, any future edge we consider will be smaller, but wait — we process descending, so the current edge is the *maximum* among the remaining? No.
    # Wait. Standard greedy:
    # Sort edges in descending order of weight.
    # For each edge (u, v, w):
    # Find sets of u and v.
    # If both sets contain a machine, we MUST cut this edge. So total_cost += w. And we don't merge? Or we union them, but make sure we don't need to cut again? Wait, if we cut it, they are no longer connected by this edge. So we do NOT union them! Or rather, we union them for the purpose of component tracking, but we don't put a machine in both?
    # Actually, standard DSU approach:
    # Initialize DSU where each node is its own set. Keep a boolean `has_machine` for each set.
    # Sort roads by time descending.
    # For each road (u, v, time):
    #   root_u = find(u)
    #   root_v = find(v)
    #   if has_machine[root_u] and has_machine[root_v]:
    #       total_time += time
    #   else:
    #       union(root_u, root_v)
    #       # new root gets has_machine = has_machine[root_u] or has_machine[root_v]
    # Is this correct?
    # Let's trace: if both roots have machines, we cut the edge (add time), and we DO NOT union them. Thus, they remain in separate components, so no path will ever connect them through this or any heavier edge. Wait, if we don't union them, can they be connected by lighter edges later? Lighter edges would be cut if both have machines. But if we don't union, can a machine from u's component connect to v's component via some other path?
    # Yes, DSU maintains connected components of the graph *after* cutting all necessary edges so far.
    # Since we go descending, we consider the most expensive edges first. If two machine-components meet at a heavy edge, we cut it. By not unioning them, we say "these two components remain separated by this cut". Any future (lighter) edges between them won't be considered if they are in different components, OR if they are later connected by lighter edges, those lighter edges will be evaluated when their time comes!
    # Wait, if we don't union, they stay separate. But what if there's a path between them through another node? DSU handles connectivity transitively. If we don't union root_u and root_v, they are in separate components.
    # Let's double check if this DSU approach is correct for HackerRank Matrix.
    # Yes! This is the standard O(N log N) or O(N alpha(N)) solution for the "Matrix" problem on HackerRank.

    parent = list(range(len(roads) + 1))
    machine_count = [0] * (len(roads) + 1)

    for m in machines:
        machine_count[m] = 1

    def find(i):
        path = []
        while parent[i] != i:
            path.append(i)
            i = parent[i]
        for node in path:
            parent[node] = i
        return i

    roads.sort(key=lambda x: x[2], reverse=True)

    total_time = 0
    for u, v, w in roads:
        root_u = find(u)
        root_v = find(v)

        has_m_u = machine_count[root_u] > 0
        has_m_v = machine_count[root_v] > 0

        if has_m_u and has_m_v:
            total_time += w
        else:
            parent[root_v] = root_u
            machine_count[root_u] = machine_count[root_u] + machine_count[root_v]

    return total_time

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    k = int(first_multiple_input[1])

    roads = []

    for _ in range(n - 1):
        roads.append(list(map(int, input().rstrip().split())))

    machines = []

    for _ in range(k):
        machines_item = int(input().strip())
        machines.append(machines_item)

    result = minTime(roads, machines)

    fptr.write(str(result) + '\n')

    fptr.close()
