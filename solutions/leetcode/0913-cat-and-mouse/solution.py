class Solution:
    def catMouseGame(self, graph):
        from collections import deque
        n=len(graph)
        q=deque()
        win={}
        degree={}
        for m in range(n):
            for c in range(1,n):
                for t in (1,2):
                    s=(m,c,t)
                    degree[s]=len(graph[m]) if t==1 else len(graph[c])-(0 in graph[c])
                    if m==0 or m==c or not degree[s]:
                        win[s]=1 if m==0 else 2 if m==c else 3-t
                        q.append(s)
        while q:
            m,c,t=q.popleft()
            w=win[m,c,t]
            if t==1:
                prev=((m,k,2) for k in graph[c] if k)
            else:
                prev=((k,c,1) for k in graph[m])
            for p in prev:
                if p in win: continue
                degree[p]-=1
                if p[2]==w or degree[p]==0:
                    win[p]=w
                    q.append(p)
        return win.get((1,2,1),0)
