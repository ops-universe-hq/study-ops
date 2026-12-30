class Solution:
    def minBishopMoves(self, source, target):
        dr = abs(source[0]-target[0])
        dc = abs(source[1]-target[1])
        if (dr+dc)%2:
            return -1
        return 1 if dr == dc else 2
