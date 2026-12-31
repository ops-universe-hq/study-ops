import sys
r,c=map(int,input().split())
g=[list(map(int,input().split())) for _ in range(r)]
def solve():
    cols=list(zip(*g))
    def weights(lines):
        m=len(lines[0])
        out=[]
        for a in lines:
            table=[]
            for w in range(m):
                for i in range(m-w):
                    v=sum(max(j,w-j) for j in range(w+1) if a[i+j])
                    inc=[0]*(max(r,c)+1)
                    for j in range(w+1):
                        if a[i+j]: inc[max(j,w-j)]+=1
                    slope=0
                    row=[]
                    for d in range(max(r,c)):
                        row.append(v)
                        slope+=inc[d]
                        v+=slope
                    table.append(row)
            out.append(table)
        return out
    rows=weights(g)
    columns=weights(cols)
    prev=None
    for h in range(r):
        cur=[]
        start=h*r-h*(h-1)//2
        for i in range(r-h):
            a=rows[i]
            b=rows[i+h]
            t=start+i
            dp=[]
            k=0
            for w in range(c):
                off=c-w+1
                for j in range(c-w):
                    val=10**12
                    if h:
                        val=min(prev[i+1][k]+a[k][h],prev[i][k]+b[k][h])
                    if w:
                        val=min(val,dp[k-off+1]+columns[j][t][w],dp[k-off]+columns[j+w][t][w])
                    dp.append(val if w or h else 0)
                    k+=1
            cur.append(dp)
        prev=cur
    return prev[0][-1]
print(solve())
