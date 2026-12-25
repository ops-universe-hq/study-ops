class Solution:
    def solveEquation(self,equation):
        a=b=0
        for sign,expr in zip([1,-1],equation.split('=')):
            for s in expr.replace('-','+-').split('+'):
                if not s: continue
                if s.endswith('x'):
                    t=s[:-1]
                    a+=sign*int(t+'1' if t in ('','-') else t)
                else: b-=sign*int(s)
        if a: return 'x='+str(b//a)
        return 'No solution' if b else 'Infinite solutions'
