import sys
from typing import List

class Solution:
    def waysToBuildRooms(self, prevRoom: List[int]) -> int:
        sys.setrecursionlimit(200000)
        MOD = 10**9 + 7

        n = len(prevRoom)
        adj = [[] for _ in range(n)]
        for i in range(1, n):
            adj[prevRoom[i]].append(i)

        sz = [0] * n
        ways = [1] * n

        # Precompute factorials and inverse factorials for combinations
        fact = [1] * (n + 1)
        inv = [1] * (n + 1)
        for i in range(1, n + 1):
            fact[i] = (fact[i - 1] * i) % MOD

        inv[n] = pow(fact[n], MOD - 2, MOD)
        for i in range(n - 1, -1, -1):
            inv[i] = (inv[i + 1] * (i + 1)) % MOD

        def nCr(n, r):
            if r < 0 or r > n:
                return 0
            return fact[n] * inv[r] % MOD * inv[n - r] % MOD

        def dfs(u):
            sz[u] = 1
            total_ways = 1
            sum_sizes = 0
            for v in adj[u]:
                dfs(v)
                sz[u] += sz[v]
                total_ways = (total_ways * ways[v]) % MOD
                total_ways = (total_ways * nCr(sum_sizes + sz[v], sz[v])) % MOD
                sum_sizes += sz[v]
            ways[u] = total_ways

        dfs(0)
        return ways[0]
