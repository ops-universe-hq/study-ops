class Solution:
    def smallestStringWithSwaps(self,s,pairs):
        from collections import defaultdict
        p=list(range(len(s)))
        def find(i):
            while p[i]!=i:
                p[i]=p[p[i]]
                i=p[i]
            return i
        for a,b in pairs: p[find(a)]=find(b)
        groups=defaultdict(list)
        for i,c in enumerate(s): groups[find(i)].append(c)
        for g in groups.values(): g.sort(reverse=True)
        return ''.join(groups[find(i)].pop() for i in range(len(s)))
