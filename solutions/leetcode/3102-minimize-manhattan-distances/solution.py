class Solution:
    def minimumDistance(self, points):
        a = sorted((x+y,i) for i,(x,y) in enumerate(points))
        b = sorted((x-y,i) for i,(x,y) in enumerate(points))
        def span(arr,i):
            hi = arr[-2 if arr[-1][1]==i else -1][0]
            lo = arr[1 if arr[0][1]==i else 0][0]
            return hi-lo
        ids = [v[1] for v in (a[0],a[-1],b[0],b[-1])]
        return min(max(span(a,i),span(b,i)) for i in ids)
