class Solution:
    def balanceSums(self, mat):
        rows = list(map(sum,mat))
        target = max(max(rows),max(map(sum,zip(*mat))))
        return len(mat)*target-sum(rows)
