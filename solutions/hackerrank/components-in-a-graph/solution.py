import math
import os
import random
import re
import sys

def componentsInGraph(gb):
    max_node = 0
    for edge in gb:
        if edge[0] > max_node:
            max_node = edge[0]
        if edge[1] > max_node:
            max_node = edge[1]

    parent = list(range(max_node + 1))
    size = [1] * (max_node + 1)

    def find(i):
        path = []
        while parent[i] != i:
            path.append(i)
            i = parent[i]
        for node in path:
            parent[node] = i
        return i

    def union(i, j):
        root_i = find(i)
        root_j = find(j)
        if root_i != root_j:
            if size[root_i] < size[root_j]:
                root_i, root_j = root_j, root_i
            parent[root_j] = root_i
            size[root_i] += size[root_j]

    for u, v in gb:
        union(u, v)

    min_size = float('inf')
    max_size = 0

    for i in range(1, max_node + 1):
        if parent[i] == i and size[i] >= 2:
            if size[i] < min_size:
                min_size = size[i]
            if size[i] > max_size:
                max_size = size[i]

    return [min_size, max_size]

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    n = int(input().strip())

    gb = []

    for _ in range(n):
        gb.append(list(map(int, input().rstrip().split())))

    result = componentsInGraph(gb)

    fptr.write(' '.join(map(str, result)))
    fptr.write('\n')

    fptr.close()
