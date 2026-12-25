class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        rows = [0] * 9
        cols = [0] * 9
        boxes = [0] * 9
        empty = []
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    empty.append((r, c))
                else:
                    bit = 1 << (int(board[r][c]) - 1)
                    rows[r] |= bit
                    cols[c] |= bit
                    boxes[(r // 3) * 3 + c // 3] |= bit
        full = (1 << 9) - 1
        def dfs(pos):
            if pos == len(empty):
                return True
            best = pos
            best_mask = 0
            fewest = 10
            for i in range(pos, len(empty)):
                r, c = empty[i]
                mask = full & ~(rows[r] | cols[c] | boxes[(r // 3) * 3 + c // 3])
                count = mask.bit_count()
                if count < fewest:
                    best, best_mask, fewest = i, mask, count
                    if count <= 1:
                        break
            if not best_mask:
                return False
            empty[pos], empty[best] = empty[best], empty[pos]
            r, c = empty[pos]
            b = (r // 3) * 3 + c // 3
            mask = full & ~(rows[r] | cols[c] | boxes[b])
            while mask:
                bit = mask & -mask
                mask -= bit
                rows[r] |= bit; cols[c] |= bit; boxes[b] |= bit
                board[r][c] = str(bit.bit_length())
                if dfs(pos + 1):
                    return True
                board[r][c] = '.'
                rows[r] ^= bit; cols[c] ^= bit; boxes[b] ^= bit
            empty[pos], empty[best] = empty[best], empty[pos]
            return False
        dfs(0)
