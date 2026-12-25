class Solution:
    def leastBricks(self,wall):
        from collections import Counter
        from itertools import accumulate
        c=Counter(x for row in wall for x in accumulate(row[:-1]))
        return len(wall)-max(c.values(),default=0)
