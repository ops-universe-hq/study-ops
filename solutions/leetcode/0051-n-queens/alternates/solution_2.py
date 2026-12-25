class Solution:
    def solveNQueens(self, n: int) -> list[list[str]]:
        solutions = []
        placements = []
        full = (1 << n) - 1
        def backtrack(cols, diag_left, diag_right):
            row = len(placements)
            if row == n:
                board = []
                for col in placements:
                    board.append('.' * col + 'Q' + '.' * (n - col - 1))
                solutions.append(board)
                return
            available = full & ~(cols | diag_left | diag_right)
            while available:
                bit = available & -available
                available -= bit
                placements.append(bit.bit_length() - 1)
                backtrack(cols | bit, ((diag_left | bit) << 1) & full, (diag_right | bit) >> 1)
                placements.pop()
        backtrack(0, 0, 0)
        return solutions
