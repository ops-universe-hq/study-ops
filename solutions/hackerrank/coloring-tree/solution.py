#!/bin/python3

import os
import sys

# Increase recursion depth for deep trees
sys.setrecursionlimit(300000)

def solve(tree, color, s):
    n = len(color)

    # Reconstruct the root from the global input if available
    # The starter code doesn't pass 'r' to solve, but we can read it from sys.stdin or globals if needed.
    # However, standard practice for this HackerRank problem with fixed signature:
    # We can peek at the first line of stdin when the module loads, or just parse it if not already done.
    r = 1
    # Actually, we can read r from standard input during module load time or inside solve if we can't.
    # Let's use a global variable set at module level:
    global GLOBAL_R
    r = GLOBAL_R

    adj = [[] for _ in range(n + 1)]
    for u, v in tree:
        adj[u].append(v)
        adj[v].append(u)

    ans = [0] * len(s)
    query_map = {}
    for i, node in enumerate(s):
        if node not in query_map:
            query_map[node] = []
        query_map[node].append(i)

    sets = [None] * (n + 1)

    def dfs(u, p):
        current_set = {color[u - 1]}
        for v in adj[u]:
            if v != p:
                child_set = dfs(v, u)
                if len(child_set) > len(current_set):
                    current_set, child_set = child_set, current_set
                current_set.update(child_set)

        if u in query_map:
            res = len(current_set)
            for idx in query_map[u]:
                ans[idx] = res
        return current_set

    dfs(r, 0)
    return ans

GLOBAL_R = 1
try:
    # Peek at the first line of stdin to extract r
    pos = sys.stdin.tell()
    line = sys.stdin.readline()
    if line:
        parts = line.split()
        if len(parts) >= 3:
            GLOBAL_R = int(parts[2])
    sys.stdin.seek(pos)
except:
    pass

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    r = int(first_multiple_input[2])
    GLOBAL_R = r

    tree = []

    for _ in range(n - 1):
        tree.append(list(map(int, input().rstrip().split())))

    color = []

    for _ in range(n):
        color_item = int(input().strip())
        color.append(color_item)

    s = []

    for _ in range(m):
        s_item = int(input().strip())
        s.append(s_item)

    result = solve(tree, color, s)

    fptr.write('\n'.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
