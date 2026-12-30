class Solution:
    def findColoredRoot(self, edges, colors):
        parent = [0]*len(colors)
        children = [0]*len(colors)
        nxt = {'R':'B','B':'W','W':'R'}
        for u,v in edges:
            if colors[u]==colors[v]:
                return -1
            if nxt[colors[u]] != colors[v]:
                u,v = v,u
            children[u] += 1
            parent[v] += 1
            if children[u]>2 or parent[v]>1:
                return -1
        return parent.index(0)
