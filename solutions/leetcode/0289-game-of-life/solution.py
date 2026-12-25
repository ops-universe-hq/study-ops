class Solution:
    def gameOfLife(self,board):
        m,n=len(board),len(board[0])
        for i in range(m):
            for j in range(n):
                c=sum(board[x][y]&1 for x in range(max(0,i-1),min(m,i+2)) for y in range(max(0,j-1),min(n,j+2)))-board[i][j]
                if c==3 or c==2 and board[i][j]: board[i][j]|=2
        for row in board:
            for j in range(n): row[j]>>=1
