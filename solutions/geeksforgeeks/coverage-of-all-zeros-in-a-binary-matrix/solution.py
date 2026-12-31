class Solution:
    def findCoverage(self, mat):
        def count(rows):
            ans = 0
            for row in rows:
                k = row.count(1)
                if k:
                    ans += 2*(len(row)-k)-row.index(1)-row[::-1].index(1)
            return ans
        return count(mat)+count(zip(*mat))
