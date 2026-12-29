class Solution:
    def placeWordInCrossword(self, board, word):
        from itertools import chain
        for row in chain(board,zip(*board)):
            for slot in ''.join(row).split('#'):
                if len(slot)==len(word):
                    for direction in (slot,slot[::-1]):
                        if all(a==' ' or a==b for a,b in zip(direction,word)):
                            return True
        return False
