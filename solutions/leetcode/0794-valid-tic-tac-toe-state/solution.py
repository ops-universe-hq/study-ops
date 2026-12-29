class Solution:
    def validTicTacToe(self,board):
        a=''.join(board)
        d=a.count('X')-a.count('O')
        if d not in (0,1): return False
        lines=board+[a[i::3] for i in range(3)]+[a[::4],a[2:7:2]]
        if 'XXX' in lines and d!=1: return False
        if 'OOO' in lines and d!=0: return False
        return True
