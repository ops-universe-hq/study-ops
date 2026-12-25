class Solution:
    def exist(self,board,word):
        from collections import Counter
        counts=Counter(c for row in board for c in row)
        if Counter(word)-counts: return False
        if counts[word[0]]>counts[word[-1]]: word=word[::-1]
        m,n=len(board),len(board[0])
        def visit(i,j,k):
            if not (0<=i<m and 0<=j<n) or board[i][j]!=word[k]: return False
            if k+1==len(word): return True
            board[i][j]=None
            ok=any(visit(x,y,k+1) for x,y in ((i+1,j),(i-1,j),(i,j+1),(i,j-1)))
            board[i][j]=word[k]
            return ok
        return any(visit(i,j,0) for i in range(m) for j in range(n))
