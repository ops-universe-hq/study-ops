class Solution:
    def sampleStats(self,count):
        from itertools import accumulate
        from bisect import bisect_right
        a=list(accumulate(count))
        n=a[-1]
        mean=sum(i*c for i,c in enumerate(count))/n
        def at(i): return bisect_right(a,i)
        median=(at((n-1)//2)+at(n//2))/2
        return [at(0),at(n-1),mean,median,count.index(max(count))]
