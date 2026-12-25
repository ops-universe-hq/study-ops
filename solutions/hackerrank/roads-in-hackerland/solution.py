import math
import os
import random
import re
import sys

#
# Complete the 'roadsInHackerland' function below.
#
# The function is expected to return a STRING.
# The function accepts following parameters:
#  1. INTEGER n
#  2. 2D_INTEGER_ARRAY roads
#

def roadsInHackerland(n, roads):
    roads.sort(key=lambda x: x[2])

    parent = list(range(n + 1))
    size = [1] * (n + 1)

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
            return True
        return False

    mst_roads = []
    for u, v, w in roads:
        if union(u, v):
            mst_roads.append((u, v, w))

    adj = [[] for _ in range(n + 1)]
    for u, v, w in mst_roads:
        adj[u].append((v, w))
        adj[v].append((u, w))

    subtree_size = [0] * (n + 1)

    def dfs(u, p):
        subtree_size[u] = 1
        for v, w in adj[u]:
            if v != p:
                dfs(v, u)
                subtree_size[u] += subtree_size[v]

    dfs(1, 0)

    counts = {}
    for u, v, w in mst_roads:
        child = u if subtree_size[u] < subtree_size[v] else v
        count = subtree_size[child] * (n - subtree_size[child])
        counts[w] = count

    if not counts:
        return "0"

    max_w = max(counts.keys())
    res_array = [0] * (max_w + 65)

    for w, count in counts.items():
        res_array[w] += count

    carry = 0
    for i in range(len(res_array)):
        total = res_array[i] + carry
        res_array[i] = total & 1
        carry = total >> 1

    while carry > 0:
        res_array.append(carry & 1)
        carry >>= 1

    while len(res_array) > 1 and res_array[-1] == 0:
        res_array.pop()

    return "".join(map(str, reversed(res_array)))

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    roads = []

    for _ in range(m):
        roads.append(list(map(int, input().rstrip().split())))

    result = roadsInHackerland(n, roads)

    fptr.write(result + '\n')

    fptr.close()
