class Solution:
    def minimumString(self, a, b, c):
        from itertools import permutations
        def merge(x,y):
            if y in x:
                return x
            for i in range(min(len(x),len(y)),-1,-1):
                if x.endswith(y[:i]):
                    return x+y[i:]
        return min((merge(merge(x,y),z) for x,y,z in permutations((a,b,c))),key=lambda s:(len(s),s))
