class Solution:
    def countPyramids(self, grid):
        def count(rows):
            n = len(grid[0])
            prev = [0]*n
            ans = 0
            for row in rows:
                cur = list(row)
                for j in range(1,n-1):
                    if row[j] and prev[j]:
                        cur[j] += min(prev[j-1],prev[j+1])
                        ans += cur[j]-1
                prev = cur
            return ans
        return count(grid)+count(reversed(grid))
