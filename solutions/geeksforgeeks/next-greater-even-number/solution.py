class Solution:
    def getNextEven(self, x):
        x = str(x)
        for i in range(len(x)-2,-1,-1):
            a = sorted(x[i:])
            for d in sorted(set(a)):
                if d <= x[i]:
                    continue
                b = a.copy()
                b.remove(d)
                for j in range(len(b)-1,-1,-1):
                    if b[j] in '02468':
                        last = b.pop(j)
                        return int(x[:i]+d+''.join(b)+last)
        return -1
