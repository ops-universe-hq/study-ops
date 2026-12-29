class Solution:
    def numSmallerByFrequency(self,queries,words):
        from bisect import bisect_right
        a=sorted(w.count(min(w)) for w in words)
        return [len(a)-bisect_right(a,q.count(min(q))) for q in queries]
