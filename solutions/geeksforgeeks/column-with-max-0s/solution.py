class Solution:
    def maxZeros(self, arr: list[list[int]]) -> int:
        n = len(arr)
        max_zeros = -1
        col_idx = -1

        for c in range(n):
            zeros_count = 0
            for r in range(n):
                if arr[r][c] == 0:
                    zeros_count += 1

            if zeros_count > max_zeros:
                max_zeros = zeros_count
                col_idx = c

        return col_idx if max_zeros > 0 else -1
