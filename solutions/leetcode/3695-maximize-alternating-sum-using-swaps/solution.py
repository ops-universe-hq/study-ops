class Solution:
    def maxAlternatingSum(self,nums,swaps):
        p=list(range(len(nums)))
        def root(i):
            while p[i]!=i:
                p[i]=p[p[i]]
                i=p[i]
            return i
        for i,j in swaps: p[root(i)]=root(j)
        groups=defaultdict(list)
        neg=Counter()
        for i,x in enumerate(nums):
            a=root(i)
            groups[a].append(x)
            neg[a]+=i%2
        return sum(nums)-2*sum(sum(sorted(v)[:neg[a]]) for a,v in groups.items())
