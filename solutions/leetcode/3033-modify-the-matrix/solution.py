from typing import List

class Solution:
    def modifiedMatrix(self, matrix: List[List[int]]) -> List[List[int]]:
        m = len(matrix)
        n = len(matrix[0])

        # Create answer as a copy of matrix
        answer = [row[:] for row in matrix]

        # Find the maximum element for each column
        col_max = [max(matrix[i][j] for i in range(m)) for j in range(n)]

        # Replace -1 with the respective column maximum
        for i in range(m):
            for j in range(n):
                if answer[i][j] == -1:
                    answer[i][j] = col_max[j]

        return answer
