class Solution:
    def movesToChessboard(self, board):
        n = len(board)
        for row in board:
            for i,x in enumerate(row):
                if x^row[0]^board[0][i]^board[0][0]:
                    return -1
        def cost(a):
            best = n+1
            for b in (0,1):
                target = [(i+b)%2 for i in range(n)]
                if sum(target)==sum(a):
                    best = min(best,sum(x!=y for x,y in zip(a,target))//2)
            return best
        ans = cost(board[0])+cost([row[0] for row in board])
        return ans if ans<=n else -1
