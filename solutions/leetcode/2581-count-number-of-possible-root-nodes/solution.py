import collections

class Solution:
    def rootCount(self, edges: list[list[int]], guesses: list[list[int]], k: int) -> int:
        n = len(edges) + 1
        adj = collections.defaultdict(list)
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        guess_set = set((u, v) for u, v in guesses)

        initial_correct = 0
        def dfs1(u, p):
            nonlocal initial_correct
            for v in adj[u]:
                if v != p:
                    if (u, v) in guess_set:
                        initial_correct += 1
                    dfs1(v, u)

        dfs1(0, -1)

        ans = 0
        def dfs2(u, p, current_correct):
            nonlocal ans
            if current_correct >= k:
                ans += 1
            for v in adj[u]:
                if v != p:
                    next_correct = current_correct
                    if (u, v) in guess_set:
                        next_correct -= 1
                    if (v, u) in guess_set:
                        next_correct += 1
                    dfs2(v, u, next_correct)

        dfs2(0, -1, initial_correct)
        return ans
