class Solution:
    def crackSafe(self, n: int, k: int) -> str:
        if n == 1:
            return "".join(str(x) for x in range(k))

        visited = set()
        ans = []

        node = "0" * (n - 1)

        def dfs(u):
            for i in range(k - 1, -1, -1):
                edge = u + str(i)
                if edge not in visited:
                    visited.add(edge)
                    dfs(edge[1:])
                    ans.append(str(i))

        dfs(node)
        return "".join(ans) + node
