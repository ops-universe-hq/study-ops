class Solution:
    def solve(self,board):
        m,n=len(board),len(board[0])
        stack=[(i,j) for i in range(m) for j in range(n) if i in (0,m-1) or j in (0,n-1)]
        while stack:
            i,j=stack.pop()
            if 0<=i<m and 0<=j<n and board[i][j]=='O':
                board[i][j]='#'
                stack.extend(((i-1,j),(i+1,j),(i,j-1),(i,j+1)))
        for row in board:
            for j,x in enumerate(row): row[j]='O' if x=='#' else 'X'
