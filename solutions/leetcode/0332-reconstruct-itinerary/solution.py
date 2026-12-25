from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        g=defaultdict(list)
        for a,b in sorted(tickets,reverse=True):g[a].append(b)
        path=[]
        def dfs(u):
            while g[u]:dfs(g[u].pop())
            path.append(u)
        dfs('JFK');return path[::-1]
