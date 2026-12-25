class Solution:
    def countPairs(self, n, edges, queries):
        from collections import Counter
        deg = [0]*(n+1)
        shared = Counter()
        for a,b in edges:
            deg[a] += 1
            deg[b] += 1
            shared[min(a,b),max(a,b)] += 1
        d = sorted(deg[1:])
        ans = []
        for q in queries:
            i,j = 0,n-1
            count = 0
            while i<j:
                if d[i]+d[j]>q:
                    count += j-i
                    j -= 1
                else:
                    i += 1
            for (a,b),v in shared.items():
                if q<deg[a]+deg[b]<=q+v:
                    count -= 1
            ans.append(count)
        return ans
