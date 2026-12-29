class Solution:
    def isBipartite(self,graph):
        color={}
        for i in range(len(graph)):
            if i in color: continue
            color[i]=0
            stack=[i]
            while stack:
                u=stack.pop()
                for v in graph[u]:
                    if v not in color:
                        color[v]=1-color[u]
                        stack.append(v)
                    elif color[v]==color[u]: return False
        return True
