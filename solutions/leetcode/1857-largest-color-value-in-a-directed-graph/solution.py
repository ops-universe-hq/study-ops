class Solution:
    def largestPathValue(self, colors, edges):
        n = len(colors)
        g = [[] for _ in colors]
        deg = [0]*n
        for a,b in edges:
            g[a].append(b)
            deg[b] += 1
        dp = [[0]*26 for _ in colors]
        q = [i for i,d in enumerate(deg) if not d]
        ans = 0
        for i in q:
            c = ord(colors[i])-97
            dp[i][c] += 1
            ans = max(ans,dp[i][c])
            for j in g[i]:
                for k,v in enumerate(dp[i]):
                    if dp[j][k]<v:
                        dp[j][k] = v
                deg[j] -= 1
                if not deg[j]:
                    q.append(j)
        return ans if len(q)==n else -1
