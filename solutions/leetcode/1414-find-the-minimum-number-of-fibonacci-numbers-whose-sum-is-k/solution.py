class Solution:
    def findMinFibonacciNumbers(self,k):
        a=[1,2]
        while a[-1]<k: a.append(a[-1]+a[-2])
        count=0
        for v in reversed(a):
            if k>=v:
                count+=1
                k-=v
        return count
