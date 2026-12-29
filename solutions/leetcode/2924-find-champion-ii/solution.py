class Solution:
    def findChampion(self, n, edges):
        roots = set(range(n))
        for u,v in edges:
            roots.discard(v)
        return roots.pop() if len(roots)==1 else -1
