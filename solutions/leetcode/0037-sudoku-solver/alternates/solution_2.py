class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        rows=[set() for _ in range(9)];cols=[set() for _ in range(9)];boxes=[set() for _ in range(9)];empty=[]
        for r in range(9):
            for c in range(9):
                x=board[r][c]
                if x=='.':empty.append((r,c))
                else:rows[r].add(x);cols[c].add(x);boxes[(r//3)*3+c//3].add(x)
        def dfs(k):
            if k==len(empty):return True
            r,c=empty[k];b=(r//3)*3+c//3
            for x in '123456789':
                if x not in rows[r] and x not in cols[c] and x not in boxes[b]:
                    board[r][c]=x;rows[r].add(x);cols[c].add(x);boxes[b].add(x)
                    if dfs(k+1):return True
                    board[r][c]='.';rows[r].remove(x);cols[c].remove(x);boxes[b].remove(x)
            return False
        dfs(0)
