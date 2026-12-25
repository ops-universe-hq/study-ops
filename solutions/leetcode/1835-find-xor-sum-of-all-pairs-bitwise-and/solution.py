class Solution:
    def getXORSum(self, arr1, arr2):
        from functools import reduce
        from operator import xor
        return reduce(xor,arr1)&reduce(xor,arr2)
