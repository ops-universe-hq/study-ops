class Solution:
    def findTheCity(self, n, edges, distanceThreshold):
        dist=[[10**9]*n for _ in range(n)]
        for i in range(n): dist[i][i]=0
        for i,j,w in edges: dist[i][j]=dist[j][i]=w
        for k,row in enumerate(dist):
            for a in dist:
                x=a[k]
                if x<=distanceThreshold:
                    for j,y in enumerate(row):
                        if x+y<a[j]: a[j]=x+y
        return min(range(n),key=lambda i:(sum(x<=distanceThreshold for x in dist[i]),-i))
