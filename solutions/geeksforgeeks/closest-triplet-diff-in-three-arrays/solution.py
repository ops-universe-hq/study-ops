class Solution:
    def findClosest(self, a, b, c):
        i = j = k = 0
        best = float('inf')
        while i<len(a) and j<len(b) and k<len(c):
            x,y,z = a[i],b[j],c[k]
            low = min(x,y,z)
            best = min(best,max(x,y,z)-low)
            if x==low:
                i += 1
            elif y==low:
                j += 1
            else:
                k += 1
        return best
