class Solution:
    def balancedSplits(self,s,queries):
        first={}
        last={}
        for i,x in enumerate(s):
            first.setdefault(x,i)
            last[x]=i
        @cache
        def solve(q):
            a,b=q
            events=sorted(t for x in first if a<=x<=b for t in (first[x],last[x]))
            m=len(events)//2
            if not m: return 0
            i=events[m-1]
            return i if i<events[m] and i<len(s)-1 else -1
        return list(map(solve,queries))
