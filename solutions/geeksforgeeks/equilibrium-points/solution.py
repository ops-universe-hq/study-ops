class Solution:
    def nullPoints(self, arr):
        out = []
        for l,r in zip(arr,arr[1:]):
            while r-l > 1e-8:
                m = (l+r)/2
                if sum(1/(m-x) for x in arr)>0:
                    l = m
                else:
                    r = m
            out.append(round((l+r)/2,2))
        return out
