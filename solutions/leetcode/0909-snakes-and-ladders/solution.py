class Solution:
    def snakesAndLadders(self,board):
        from collections import deque
        n=len(board)
        q=deque([(1,0)])
        seen={1}
        while q:
            i,d=q.popleft()
            if i==n*n: return d
            for j in range(i+1,min(n*n,i+6)+1):
                r,c=divmod(j-1,n)
                v=board[n-1-r][c if r%2==0 else n-1-c]
                if v!=-1: j=v
                if j not in seen:
                    seen.add(j)
                    q.append((j,d+1))
        return -1
