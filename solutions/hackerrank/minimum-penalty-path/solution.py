#!/bin/python3

import math
import os
import random
import re
import sys
from collections import defaultdict, deque

def beautifulPath(edges, A, B):
    graph = defaultdict(list)
    for u, v, c in edges:
        graph[u].append((v, c))
        graph[v].append((u, c))

    visited = set()
    queue = deque([(A, 0)])
    visited.add((A, 0))

    min_penalty = -1

    while queue:
        u, penalty = queue.popleft()

        if u == B:
            if min_penalty == -1 or penalty < min_penalty:
                min_penalty = penalty

        for v, c in graph[u]:
            new_penalty = penalty | c
            if (v, new_penalty) not in visited:
                visited.add((v, new_penalty))
                queue.append((v, new_penalty))

    return min_penalty

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    edges = []

    for _ in range(m):
        edges.append(list(map(int, input().rstrip().split())))

    second_multiple_input = input().rstrip().split()

    A = int(second_multiple_input[0])

    B = int(second_multiple_input[1])

    result = beautifulPath(edges, A, B)

    fptr.write(str(result) + '\n')

    fptr.close()
