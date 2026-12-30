def solveNQueens(N):
    ans=[]
    rows=["."*i+"Q"+"."*(N-i-1) for i in range(N)]
    def search(board,cols,left,right):
        if len(board)==N:
            ans.append(board)
            return
        for i in range(N):
            bit=1<<i
            if not (cols|left|right)&bit:
                search(board+[rows[i]],cols|bit,(left|bit)<<1,(right|bit)>>1)
    search([],0,0,0)
    return ans
