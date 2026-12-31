class Solution:
    def nextPalin(self, n):
        k = len(n)//2
        a = list(n[:k])
        i = k-2
        while i>=0 and a[i]>=a[i+1]:
            i -= 1
        if i<0:
            return '-1'
        j = k-1
        while a[j]<=a[i]:
            j -= 1
        a[i],a[j] = a[j],a[i]
        a[i+1:] = reversed(a[i+1:])
        s = ''.join(a)
        return s+n[k:len(n)-k]+s[::-1]
