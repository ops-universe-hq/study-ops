class Solution:
    def findMoves(self, chairs, passengers):
        return sum(abs(a-b) for a,b in zip(sorted(chairs),sorted(passengers)))
