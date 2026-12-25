class Solution:
    def minimumRounds(self, tasks: list[int]) -> int:
        from collections import Counter
        counts=Counter(tasks)
        return -1 if 1 in counts.values() else sum((v+2)//3 for v in counts.values())
