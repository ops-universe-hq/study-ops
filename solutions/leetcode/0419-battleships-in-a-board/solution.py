class Solution:
    def countBattleships(self,board):
        count=0
        for i,row in enumerate(board):
            for j,x in enumerate(row):
                if x!='X': continue
                if i and board[i-1][j]=='X': continue
                if j and row[j-1]=='X': continue
                count+=1
        return count
