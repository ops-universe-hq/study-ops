class Solution:
    def closestMeetingNode(self, edges, node1, node2):
        def distances(u):
            d = [len(edges)]*len(edges)
            step = 0
            while u!=-1 and d[u]==len(edges):
                d[u] = step
                step += 1
                u = edges[u]
            return d
        a,b = distances(node1),distances(node2)
        best = len(edges)
        result = -1
        for i in range(len(edges)):
            cost = max(a[i],b[i])
            if cost<best:
                best,result = cost,i
        return result
