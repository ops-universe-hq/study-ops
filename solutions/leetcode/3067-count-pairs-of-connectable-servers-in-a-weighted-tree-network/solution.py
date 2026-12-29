class Solution:
    def countPairsOfConnectableServers(self, edges, signalSpeed):
        graph = [[] for _ in range(len(edges)+1)]
        for u,v,w in edges:
            graph[u].append((v,w))
            graph[v].append((u,w))
        ans = []
        for root,row in enumerate(graph):
            seen = pairs = 0
            for v,d in row:
                stack = [(v,root,d)]
                count = 0
                while stack:
                    x,p,dist = stack.pop()
                    count += dist%signalSpeed==0
                    for y,w in graph[x]:
                        if y!=p:
                            stack.append((y,x,dist+w))
                pairs += seen*count
                seen += count
            ans.append(pairs)
        return ans
