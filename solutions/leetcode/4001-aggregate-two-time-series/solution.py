class Solution:
    def aggregateTimeSeries(self, series1, series2):
        a,b = dict(series1),dict(series2)
        x = y = 0
        ans = []
        for t in sorted(a.keys() | b.keys(),reverse=True):
            x = a.get(t,x)
            y = b.get(t,y)
            ans.append([t,x+y])
        return ans[::-1]
