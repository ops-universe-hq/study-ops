class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        out=[];cols=set();d1=set();d2=set();pos=[]
        def dfs(r):
            if r==n:out.append(['.'*c+'Q'+'.'*(n-c-1) for c in pos]);return
            for c in range(n):
                if c in cols or r-c in d1 or r+c in d2:continue
                cols.add(c);d1.add(r-c);d2.add(r+c);pos.append(c);dfs(r+1);pos.pop();cols.remove(c);d1.remove(r-c);d2.remove(r+c)
        dfs(0);return out
