#!/bin/python3

import math
import os
import random
import re
import sys

def tripartiteMatching(n, g1, g2, g3):
    adj1 = [[] for _ in range(n + 1)]
    for u, v in g1:
        adj1[u].append(v)
        adj1[v].append(u)

    adj2 = [[] for _ in range(n + 1)]
    for u, v in g2:
        adj2[u].append(v)
        adj2[v].append(u)

    adj3 = [[] for _ in range(n + 1)]
    for u, v in g3:
        adj3[u].append(v)
        adj3[v].append(u)

    for i in range(1, n + 1):
        adj1[i] = set(adj1[i])
        adj2[i] = set(adj2[i])
        adj3[i] = set(adj3[i])

    deg3 = [len(adj3[i]) for i in range(n + 1)]
    threshold = int(math.isqrt(2 * (len(g3) + len(g1) + len(g2)))) + 1

    heavy = [i for i in range(1, n + 1) if deg3[i] >= threshold]
    heavy_set = set(heavy)

    ans = 0

    for a in range(1, n + 1):
        for b in adj1[a]:
            if b == a:
                continue
            common = adj2[b].intersection(adj3[a])
            for c in common:
                if c != a and c != b:
                    ans += 1

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    m1 = int(input().strip())

    g1 = []

    for _ in range(m1):
        g1.append(list(map(int, input().rstrip().split())))

    m2 = int(input().strip())

    g2 = []

    for _ in range(m2):
        g2.append(list(map(int, input().rstrip().split())))

    m3 = int(input().strip())

    g3 = []

    for _ in range(m3):
        g3.append(list(map(int, input().rstrip().split())))

    result = tripartiteMatching(n, g1, g2, g3)

    fptr.write(str(result) + '\n')

    fptr.close()
