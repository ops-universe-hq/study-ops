class Solution:
    def smallestNumber(self, s):
        last = {c:i for i,c in enumerate(s)}
        a = list(s)
        for i,c in enumerate(s):
            for d in range(0 if i else 1,int(c)):
                j = last.get(str(d),-1)
                if j>i:
                    a[i],a[j] = a[j],a[i]
                    return ''.join(a)
        return s
