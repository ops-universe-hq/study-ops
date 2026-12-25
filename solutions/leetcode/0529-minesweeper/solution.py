class Solution:
    def updateBoard(self,board,click):
        i,j=click
        if board[i][j]=='M':
            board[i][j]='X'
            return board
        m,n=len(board),len(board[0])
        stack=[click]
        while stack:
            i,j=stack.pop()
            if board[i][j]!='E': continue
            neighbors=[(x,y) for x in range(max(0,i-1),min(m,i+2)) for y in range(max(0,j-1),min(n,j+2))]
            count=sum(board[x][y]=='M' for x,y in neighbors)
            board[i][j]=str(count) if count else 'B'
            if not count: stack.extend(neighbors)
        return board
