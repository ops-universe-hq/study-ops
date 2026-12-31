class Solution:
    def findPermutationDifference(self, s, t):
        from collections import defaultdict, deque
        positions = defaultdict(deque)
        for j,c in enumerate(t):
            positions[c].append(j)
        return sum(abs(i-positions[c].popleft()) for i,c in enumerate(s))
