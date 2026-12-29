class Solution:
    def findPairs(self, arr):
        pairs = {}
        for i,x in enumerate(arr):
            for j in range(i):
                s = x+arr[j]
                if s in pairs:
                    a,b = pairs[s]
                    if i!=a and j!=a and j!=b:
                        return True
                else:
                    pairs[s] = (i,j)
        return False
