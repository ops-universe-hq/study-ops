class Solution:
    def checkMove(self, board, rMove, cMove, color):
        other = 'B' if color == 'W' else 'W'
        for dr in (-1,0,1):
            for dc in (-1,0,1):
                if dr == dc == 0:
                    continue
                r,c = rMove+dr,cMove+dc
                length = 0
                while 0<=r<8 and 0<=c<8 and board[r][c]==other:
                    length += 1
                    r += dr
                    c += dc
                if length and 0<=r<8 and 0<=c<8 and board[r][c]==color:
                    return True
        return False
