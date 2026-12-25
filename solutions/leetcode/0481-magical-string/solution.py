class Solution:
    def magicalString(self, n):
        a=[1,2,2]
        i=2
        while len(a)<n:
            a.extend([3-a[-1]]*a[i])
            i+=1
        return a[:n].count(1)
