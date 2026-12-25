class Solution:
    def solveSudoku(self, mat: list[list[int]]) -> None:
        def is_valid(board, row, col, num):
            # Check row
            for c in range(9):
                if board[row][c] == num:
                    return False

            # Check column
            for r in range(9):
                if board[r][col] == num:
                    return False

            # Check 3x3 subgrid
            start_r = (row // 3) * 3
            start_c = (col // 3) * 3
            for r in range(3):
                for c in range(3):
                    if board[start_r + r][start_c + c] == num:
                        return False

            return True

        def backtrack(board):
            for r in range(9):
                for c in range(9):
                    if board[r][c] == 0:
                        for num in range(1, 10):
                            if is_valid(board, r, c, num):
                                board[r][c] = num
                                if backtrack(board):
                                    return True
                                board[r][c] = 0
                        return False
            return True

        backtrack(mat)
