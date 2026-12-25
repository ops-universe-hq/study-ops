class Solution:
    def allPathsSourceTarget(self, graph):
        paths=[]
        def visit(u,path):
            if u==len(graph)-1:
                paths.append(path)
                return
            for v in graph[u]:
                visit(v,path+[v])
        visit(0,[0])
        return paths
