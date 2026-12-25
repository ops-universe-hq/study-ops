class Solution:
    def pathsWithMaxScore(self, board):
        n = len(board)
        d = {(n-1,n-1):(0,1)}
        for i in reversed(range(n)):
            for j in reversed(range(n)):
                c = board[i][j]
                if c in 'XS':
                    continue
                opts = [d[p] for p in ((i+1,j),(i,j+1),(i+1,j+1)) if p in d]
                if opts:
                    best = max(opts)[0]
                    count = sum(k for v,k in opts if v==best)
                    d[i,j] = (best+(0 if c=='E' else int(c)),count%1000000007)
        return list(d.get((0,0),(0,0)))
