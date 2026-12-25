class Solution:
    def isValidSerialization(self,preorder):
        slots=1
        for x in preorder.split(','):
            if not slots: return False
            slots+=-1 if x=='#' else 1
        return slots==0
