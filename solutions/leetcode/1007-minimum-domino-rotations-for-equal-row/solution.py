class Solution:
    def minDominoRotations(self,tops,bottoms):
        best=len(tops)+1
        for x in (tops[0],bottoms[0]):
            if all(x in pair for pair in zip(tops,bottoms)):
                best=min(best,len(tops)-max(tops.count(x),bottoms.count(x)))
        return best if best<=len(tops) else -1
