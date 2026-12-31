class Solution:
    def solveQueries(self,n,queries):
        g=[[0]*n for _ in range(n)]
        for a,b,c,d in queries:
            g[a][b]+=1
            if c+1<n: g[c+1][b]-=1
            if d+1<n: g[a][d+1]-=1
            if c+1<n and d+1<n: g[c+1][d+1]+=1
        for i,row in enumerate(g):
            s=0
            for j,x in enumerate(row):
                s+=x
                row[j]=s+(g[i-1][j] if i else 0)
        return g
