class Solution:
    def longestBalanced(self, s):
        best = run = 0
        prev = ''
        first = {(0,0):-1}
        a = b = 0
        for i,c in enumerate(s):
            run = run+1 if c==prev else 1
            prev = c
            a += (c=='a')-(c=='c')
            b += (c=='b')-(c=='c')
            best = max(best,run,i-first.setdefault((a,b),i))
        for x,y in ('ab','ac','bc'):
            first = {0:-1}
            d = 0
            for i,c in enumerate(s):
                if c!=x and c!=y:
                    first = {0:i}
                    d = 0
                else:
                    d += 1 if c==x else -1
                    best = max(best,i-first.setdefault(d,i))
        return best
