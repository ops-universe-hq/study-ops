from collections import deque
def printShortestPath(n, i_start, j_start, i_end, j_end):
    moves=[(-2,-1,'UL'),(-2,1,'UR'),(0,2,'R'),(2,1,'LR'),(2,-1,'LL'),(0,-2,'L')]
    start=(i_start,j_start); target=(i_end,j_end)
    q=deque([start]); parent={start:None}; pmove={}
    while q:
        r,c=q.popleft()
        if (r,c)==target: break
        for dr,dc,name in moves:
            nr,nc=r+dr,c+dc
            if 0<=nr<n and 0<=nc<n and (nr,nc) not in parent:
                parent[(nr,nc)]=(r,c); pmove[(nr,nc)]=name; q.append((nr,nc))
    if target not in parent: print('Impossible'); return
    path=[]; cur=target
    while cur!=start: path.append(pmove[cur]); cur=parent[cur]
    path.reverse(); print(len(path)); print(' '.join(path))
n=int(input()); a=list(map(int,input().split()))
printShortestPath(n,*a)
