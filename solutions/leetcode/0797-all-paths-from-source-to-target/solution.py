class Solution:
    def allPathsSourceTarget(self, graph):
        ans=[]
        def dfs(u,path):
            if u==len(graph)-1:
                ans.append(path)
                return
            for v in graph[u]:
                dfs(v,path+[v])
        dfs(0,[0])
        return ans
