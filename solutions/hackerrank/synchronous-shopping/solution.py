import math
import os
import random
import re
import sys
import heapq

def shop(n, k, centers, roads):
    fish = [0] * (n + 1)
    for i in range(n):
        data = list(map(int, centers[i].split()))
        mask = 0
        for f in data[1:]:
            mask |= (1 << (f - 1))
        fish[i + 1] = mask

    adj = [[] for _ in range(n + 1)]
    for u, v, w in roads:
        adj[u].append((v, w))
        adj[v].append((u, w))

    max_mask = (1 << k) - 1
    dist = [[float('inf')] * (max_mask + 1) for _ in range(n + 1)]

    start_fish = fish[1]
    dist[1][start_fish] = 0
    pq = [(0, 1, start_fish)]

    while pq:
        d, u, mask = heapq.heappop(pq)

        if d > dist[u][mask]:
            continue

        for v, w in adj[u]:
            next_mask = mask | fish[v]
            if dist[u][mask] + w < dist[v][next_mask]:
                dist[v][next_mask] = dist[u][mask] + w
                heapq.heappush(pq, (dist[v][next_mask], v, next_mask))

    ans = float('inf')
    for m1 in range(max_mask + 1):
        for m2 in range(max_mask + 1):
            if (m1 | m2) == max_mask:
                t = max(dist[n][m1], dist[n][m2])
                if t < ans:
                    ans = t

    return ans

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    first_multiple_input = input().rstrip().split()

    n = int(first_multiple_input[0])

    m = int(first_multiple_input[1])

    k = int(first_multiple_input[2])

    centers = []

    for _ in range(n):
        centers_item = input()
        centers.append(centers_item)

    roads = []

    for _ in range(m):
        roads.append(list(map(int, input().rstrip().split())))

    res = shop(n, k, centers, roads)

    fptr.write(str(res) + '\n')

    fptr.close()
