class Solution:
    def winnerOfGame(self, colors):
        moves = {'A':0,'B':0}
        for i in range(1,len(colors)-1):
            if colors[i-1]==colors[i]==colors[i+1]:
                moves[colors[i]] += 1
        return moves['A']>moves['B']
