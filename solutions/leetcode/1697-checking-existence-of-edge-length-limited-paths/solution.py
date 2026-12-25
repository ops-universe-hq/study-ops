class Solution:
    def distanceLimitedPathsExist(self, n, edgeList, queries):
        p = list(range(n))
        def root(x):
            while p[x]!=x:
                p[x] = p[p[x]]
                x = p[x]
            return x
        edgeList.sort(key=lambda e:e[2])
        ans = [False]*len(queries)
        i = 0
        for j in sorted(range(len(queries)),key=lambda j:queries[j][2]):
            a,b,d = queries[j]
            while i<len(edgeList) and edgeList[i][2]<d:
                x,y,_ = edgeList[i]
                p[root(x)] = root(y)
                i += 1
            ans[j] = root(a)==root(b)
        return ans
