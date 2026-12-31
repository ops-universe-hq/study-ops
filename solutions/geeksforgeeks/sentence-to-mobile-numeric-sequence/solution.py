class Solution:
    def printSequence(self, s):
        keys = {' ':'0'}
        for i,row in enumerate('ABC DEF GHI JKL MNO PQRS TUV WXYZ'.split(),2):
            for j,c in enumerate(row,1):
                keys[c] = str(i)*j
        return ''.join(keys[c] for c in s)
