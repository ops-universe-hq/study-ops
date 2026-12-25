import sys

# Increase recursion depth for deep trees
sys.setrecursionlimit(200000)

class Solution:
    def findAnswer(self, parent: list[int], s: str) -> list[bool]:
        n = len(parent)
        adj = [[] for _ in range(n)]
        for i in range(1, n):
            adj[parent[i]].append(i)

        tin = [0] * n
        tout = [0] * n
        tour = []
        timer = 0

        def dfs_tour(u):
            nonlocal timer
            tin[u] = timer
            for v in adj[u]:
                dfs_tour(v)
            tour.append(s[u])
            tout[u] = timer
            timer += 1

        dfs_tour(0)

        # Build rolling hash for 'tour' and its reverse
        MOD1 = 10**9 + 7
        MOD2 = 10**9 + 9
        BASE = 31

        m = len(tour)
        pow1 = [1] * (m + 1)
        pow2 = [1] * (m + 1)
        for i in range(m):
            pow1[i+1] = (pow1[i] * BASE) % MOD1
            pow2[i+1] = (pow2[i] * BASE) % MOD2

        h1 = [0] * (m + 1)
        h2 = [0] * (m + 1)
        rh1 = [0] * (m + 1)
        rh2 = [0] * (m + 1)

        for i in range(m):
            val = ord(tour[i]) - ord('a') + 1
            h1[i+1] = (h1[i] * BASE + val) % MOD1
            h2[i+1] = (h2[i] * BASE + val) % MOD2

        rev_tour = tour[::-1]
        for i in range(m):
            val = ord(rev_tour[i]) - ord('a') + 1
            rh1[i+1] = (rh1[i] * BASE + val) % MOD1
            rh2[i+1] = (rh2[i] * BASE + val) % MOD2

        def get_hash(L, R):
            # 0-indexed [L, R] in tour
            length = R - L + 1
            v1 = (h1[R+1] - h1[L] * pow1[length]) % MOD1
            v2 = (h2[R+1] - h2[L] * pow2[length]) % MOD2
            return (v1, v2)

        def get_rev_hash(L, R):
            # Corresponds to [L, R] reversed, which is [m - 1 - R, m - 1 - L] in rev_tour
            rL = m - 1 - R
            rR = m - 1 - L
            length = R - L + 1
            v1 = (rh1[rR+1] - rh1[rL] * pow1[length]) % MOD1
            v2 = (rh2[rR+1] - rh2[rL] * pow2[length]) % MOD2
            return (v1, v2)

        # subtree of u corresponds to range [tin[u], tout[u]] in tour
        ans = [False] * n
        for i in range(n):
            L = tin[i]
            R = tout[i]
            if get_hash(L, R) == get_rev_hash(L, R):
                ans[i] = True

        return ans
