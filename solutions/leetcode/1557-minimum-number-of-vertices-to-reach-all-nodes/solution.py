class Solution:
    def findSmallestSetOfVertices(self, n, edges):
        incoming={b for a,b in edges}
        return [x for x in range(n) if x not in incoming]
