class Solution:
    def shortestCommonSupersequence(self, str1, str2):
        a,b = str1,str2
        i,j = len(a),len(b)
        dp = [[0]*(j+1) for _ in range(i+1)]
        for x,u in enumerate(a,1):
            for y,v in enumerate(b,1):
                if u==v:
                    dp[x][y] = dp[x-1][y-1]+1
                else:
                    dp[x][y] = max(dp[x-1][y],dp[x][y-1])
        out = []
        while i and j:
            if a[i-1]==b[j-1]:
                i -= 1
                j -= 1
                out.append(a[i])
            elif dp[i-1][j]>dp[i][j-1]:
                i -= 1
                out.append(a[i])
            else:
                j -= 1
                out.append(b[j])
        return a[:i]+b[:j]+''.join(out[::-1])
