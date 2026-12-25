import heapq

class Solution:
    def findSmallestRange(self, mat):
        k = len(mat)
        min_heap = []
        current_max = float('-inf')

        for i in range(k):
            val = mat[i][0]
            heapq.heappush(min_heap, (val, i, 0))
            current_max = max(current_max, val)

        best_range = [float('-inf'), float('inf')]

        while True:
            val, row_idx, col_idx = heapq.heappop(min_heap)

            if current_max - val < best_range[1] - best_range[0]:
                best_range = [val, current_max]
            elif current_max - val == best_range[1] - best_range[0]:
                if val < best_range[0]:
                    best_range = [val, current_max]

            if col_idx + 1 < len(mat[row_idx]):
                next_val = mat[row_idx][col_idx + 1]
                heapq.heappush(min_heap, (next_val, row_idx, col_idx + 1))
                current_max = max(current_max, next_val)
            else:
                break

        return best_range
