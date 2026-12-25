class Solution:
    def countEdges(self, adj: list[list[int]]) -> int:
        total_degrees = sum(len(neighbors) for neighbors in adj)
        return total_degrees // 2
