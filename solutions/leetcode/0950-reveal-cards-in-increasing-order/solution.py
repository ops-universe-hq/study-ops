class Solution:
    def deckRevealedIncreasing(self,deck):
        from collections import deque
        d=deque()
        for x in sorted(deck,reverse=True):
            d.rotate(1)
            d.appendleft(x)
        return list(d)
