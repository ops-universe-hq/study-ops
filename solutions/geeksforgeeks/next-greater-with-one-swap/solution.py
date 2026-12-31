class Solution:
    def nextHigher(self, num):
        a = list(num)
        for i in range(len(a)-2,-1,-1):
            if a[i]<a[i+1]:
                j = i+1
                while j+1<len(a) and a[j+1]>a[i]:
                    j += 1
                while j>i+1 and a[j-1]==a[j]:
                    j -= 1
                a[i],a[j] = a[j],a[i]
                return ''.join(a)
        return '-1'
