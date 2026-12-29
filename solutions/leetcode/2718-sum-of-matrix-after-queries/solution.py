class Solution:
    def matrixSumQueries(self, n, queries):
        seen = [set(),set()]
        total = 0
        for kind,i,value in reversed(queries):
            if i not in seen[kind]:
                seen[kind].add(i)
                total += value*(n-len(seen[1-kind]))
        return total
