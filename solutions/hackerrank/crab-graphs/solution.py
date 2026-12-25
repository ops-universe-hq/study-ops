#!/bin/python3

import math
import os
import random
import re
import sys
from collections import deque

class Dinic:
    def __init__(self, n):
        self.n = n
        self.graph = [[] for _ in range(n)]
        self.level = [0] * n
        self.ptr = [0] * n

    def add_edge(self, u, v, w):
        self.graph.append([u, v, w, len(self.graph[1]) if u == 1 else 0]) # placeholder, handled below

    def add_edge_directed(self, u, v, w):
        self.graph[u].append([v, w, len(self.graph[v])])
        self.graph[v].append([u, 0, len(self.graph[u]) - 1])

    def bfs(self, s, t):
        self.level = [-1] * self.n
        self.level[s] = 0
        q = deque([s])
        while q:
            v = q.popleft()
            for neighbor, cap, rev_idx in self.graph[v]:
                if cap > 0 and self.level[neighbor] == -1:
                    self.level[neighbor] = self.level[v] + 1
                    q.append(neighbor)
        return self.level[t] != -1

    def dfs(self, v, t, pushed):
        if pushed == 0:
            return 0
        if v == t:
            return pushed
        for cid in range(self.ptr[v], len(self.graph[v])):
            self.ptr[v] = cid
            neighbor, cap, rev_idx = self.graph[v][cid]
            if self.level[v] + 1 != self.level[neighbor] or cap == 0:
                continue
            tr = self.dfs(neighbor, t, min(pushed, cap))
            if tr == 0:
                continue
            self.graph[v][cid][1] -= tr
            self.graph[neighbor][rev_idx][1] += tr
            return tr
        return 0

    def max_flow(self, s, t):
        flow = 0
        while self.bfs(s, t):
            self.ptr = [0] * self.n
            while True:
                pushed = self.dfs(s, t, float('inf'))
                if pushed == 0:
                    break
                flow += pushed
        return flow

def crabGraphs(n, t, graph):
    # Vertices are 1 to n.
    # We can model this as a maximum flow problem.
    # Each vertex i can act as a HEAD, or as a FOOT, or neither.
    # To handle vertex capacities (a head can have at most T feet,
    # and a vertex can only be used as a foot at most once across all crabs),
    # we split each vertex into two nodes in the flow network:
    # i_in and i_out.

    # Source = 0, Sink = 2*n + 1
    source = 0
    sink = 2 * n + 1

    dinic = Dinic(sink + 1)

    # Adjacency list for original graph
    adj = [[] for _ in range(n + 1)]
    for u, v in graph:
        adj[u].append(v)
        adj[v].append(u)

    for i in range(1, n + 1):
        # i_in = i, i_out = i + n
        i_in = i
        i_out = i + n

        # Capacity for being a head: T feet
        dinic.add_edge_directed(source, i_in, min(t, len(adj[i])))

        # Capacity for being a foot: 1 usage total
        dinic.add_edge_directed(i_out, sink, 1)

    for u, v in graph:
        # If u is head, v can be its foot: u_in -> v_out
        dinic.add_edge_directed(u, v + n, 1)
        # If v is head, u can be its foot: v_in -> u_out
        dinic.add_edge_directed(v, u + n, 1)

    return dinic.max_flow(source, sink)

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')

    c = int(input().strip())

    for c_itr in range(c):
        first_multiple_input = input().rstrip().split()

        n = int(first_multiple_input[0])

        t = int(first_multiple_input[1])

        m = int(first_multiple_input[2])

        graph = []

        for _ in range(m):
            graph.append(list(map(int, input().rstrip().split())))

        result = crabGraphs(n, t, graph)

        fptr.write(str(result) + '\n')

    fptr.close()
