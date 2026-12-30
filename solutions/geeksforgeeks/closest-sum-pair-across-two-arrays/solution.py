class Solution:
    def findClosestPair(self, arr1, arr2, x):
        i,j = 0,len(arr2)-1
        best = float('inf')
        while i < len(arr1) and j >= 0:
            d = arr1[i]+arr2[j]-x
            if abs(d) < best:
                best = abs(d)
                pair = [arr1[i],arr2[j]]
            if d < 0:
                i += 1
            else:
                j -= 1
        return pair
