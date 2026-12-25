class Solution:
    def criticalConnections(self, n: int, connections: List[List[int]]) -> List[List[int]]:
        g=[[] for _ in range(n)]
        for a,b in connections:g[a].append(b);g[b].append(a)
        disc=[-1]*n;low=[0]*n;time=0;ans=[]
        def dfs(u,parent):
            nonlocal time
            disc[u]=low[u]=time;time+=1
            for v in g[u]:
                if v==parent:continue
                if disc[v]<0:
                    dfs(v,u);low[u]=min(low[u],low[v])
                    if low[v]>disc[u]:ans.append([u,v])
                else:low[u]=min(low[u],disc[v])
        dfs(0,-1);return ans
