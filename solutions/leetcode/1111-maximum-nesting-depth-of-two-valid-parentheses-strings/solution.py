class Solution:
    def maxDepthAfterSplit(self,seq):
        return [(i%2)^int(c==')') for i,c in enumerate(seq)]
