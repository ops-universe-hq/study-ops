class Solution:
    def maxAverageRatio(self,classes,extraStudents):
        from heapq import heapify,heapreplace
        def entry(a,b): return ((a-b)/(b*(b+1)),a,b)
        h=[entry(a,b) for a,b in classes]
        heapify(h)
        for _ in range(extraStudents):
            _,a,b=h[0]
            heapreplace(h,entry(a+1,b+1))
        return sum(a/b for _,a,b in h)/len(h)
