class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        n=len(grid); neg=-10**9
        dp=[[neg]*n for _ in range(n)]
        dp[0][0]=grid[0][0]
        for t in range(1,2*n-1):
            cur=[[neg]*n for _ in range(n)]
            lo=max(0,t-n+1); hi=min(n-1,t)
            for r1 in range(lo,hi+1):
                c1=t-r1
                if grid[r1][c1]==-1: continue
                for r2 in range(lo,hi+1):
                    c2=t-r2
                    if grid[r2][c2]==-1: continue
                    best=dp[r1][r2]
                    if r1>0: best=max(best,dp[r1-1][r2])
                    if r2>0: best=max(best,dp[r1][r2-1])
                    if r1>0 and r2>0: best=max(best,dp[r1-1][r2-1])
                    if best!=neg:
                        cur[r1][r2]=best+grid[r1][c1]+(grid[r2][c2] if r1!=r2 else 0)
            dp=cur
        return max(0,dp[n-1][n-1])
