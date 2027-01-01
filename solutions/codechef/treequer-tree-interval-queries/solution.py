from bisect import bisect_right
import sys
input=sys.stdin.buffer.readline
def main():
    n,q,b=map(int,input().split())
    adj=[[] for _ in range(n+1)]
    for _ in range(n-1):
        u,v=map(int,input().split())
        adj[u].append(v)
        adj[v].append(u)
    pos=[0]*(n+1)
    parent=[0]*(n+2)
    after=[n+1]*(n+2)
    stack=[1]
    t=0
    while stack:
        u=stack.pop()
        if u<0:
            after[pos[-u]]=t+1
            continue
        t+=1
        pos[u]=t
        stack.append(-u)
        for v in sorted(adj[u],reverse=True):
            if pos[v]:
                parent[t]=pos[v]
            else:stack.append(v)
    del adj,pos
    parent[n+1]=-1
    jump=[after]
    for _ in range(n.bit_length()-1):
        a=jump[-1]
        jump.append([a[v] for v in a])
    levels=range(len(jump)-1,-1,-1)
    last=0
    out=[]
    for _ in range(q):
        k=int(input())
        mask=last*b
        edges=[x^mask for x in map(int,input().split())]
        for i in range(1,2*k,2):edges[i]+=1
        last=0
        for i in range(0,2*k,2):
            u=edges[i]
            stop=edges[i+1]
            while u<stop:
                idx=bisect_right(edges,parent[u],0,i)
                low=edges[idx-1] if idx else 0
                count=1
                if after[u]<stop and parent[after[u]]>=low:
                    for h in levels:
                        v=jump[h][u]
                        if v<stop and parent[v]>=low:
                            u=v
                            count+=1<<h
                if idx%2==0:last+=count
                u=after[u]
        out.append(last)
    print(*out,sep='\n')
main()
