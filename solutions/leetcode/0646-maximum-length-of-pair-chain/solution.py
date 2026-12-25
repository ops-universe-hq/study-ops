class Solution:
    def findLongestChain(self,pairs):
        end=-float('inf')
        total=0
        for a,b in sorted(pairs,key=lambda x:x[1]):
            if a>end:
                total+=1
                end=b
        return total
