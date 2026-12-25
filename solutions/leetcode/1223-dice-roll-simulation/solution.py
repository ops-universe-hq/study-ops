class Solution:
    def dieSimulator(self, n, rollMax):
        mod = 1000000007
        sums = [1]
        ways = [[0]*6]
        for i in range(1,n+1):
            row = []
            for j,k in enumerate(rollMax):
                v = sums[-1]
                r = i-k-1
                if r>=0:
                    v -= sums[r]-ways[r][j]
                row.append(v%mod)
            sums.append(sum(row)%mod)
            ways.append(row)
        return sums[-1]
