#!/bin/python3

import os
import sys

# Increase recursion depth just in case the tree is deep
sys.setrecursionlimit(200000)

def deforestation(n, tree):
    adj = [[] for _ in range(n + 1)]
    for u, v in tree:
        adj[u].append(v)
        adj[v].append(u)

    def get_nim(u, p):
        # Using the standard reduction for rooted tree games (often related to Hackenbush/Colon Principle)
        # For a node u with children c1, c2, ..., we compute:
        # nim_sum = XOR over children of (get_nim(c) + 1)
        res = 0
        for v in adj[u]:
            if v != p:
                res ^= (get_nim(v, u) + 1)
        return res

    return "Alice" if get_nim(1, 0) != 0 else "Bob"

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    t = int(input().strip())

    for t_itr in range(t):
        n = int(input().strip())

        tree = []

        for _ in range(n - 1):
            tree.append(list(map(int, input().rstrip().split())))

        result = deforestation(n, tree)

        fptr.write(result + '\n')

    fptr.close()
