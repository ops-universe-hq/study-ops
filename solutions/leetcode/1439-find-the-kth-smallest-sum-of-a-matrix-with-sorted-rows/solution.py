import heapq

class Solution:
    def kthSmallest(self, mat: list[list[int]], k: int) -> int:
        current_sums = [0]
        for row in mat:
            next_sums = []
            for s in current_sums:
                for val in row:
                    next_sums.append(s + val)
            current_sums = sorted(next_sums)[:k]
        return current_sums[k - 1]
