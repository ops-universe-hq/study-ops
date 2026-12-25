class Solution:
    def basicCalculatorIV(self, expression, evalvars, evalints):
        import re
        from collections import Counter
        env = dict(zip(evalvars,evalints))
        tokens = re.findall(r'[a-z]+|[0-9]+|[^ ]',expression)[::-1]
        prec = {'+':1,'-':1,'*':2}
        def parse(level):
            t = tokens.pop()
            if t=='(':
                a = parse(0)
                tokens.pop()
            elif t.isdigit():
                a = Counter({():int(t)})
            elif t in env:
                a = Counter({():env[t]})
            else:
                a = Counter({(t,):1})
            while tokens and prec.get(tokens[-1],0)>level:
                op = tokens.pop()
                b = parse(prec[op])
                if op=='+':
                    a.update(b)
                elif op=='-':
                    a.subtract(b)
                else:
                    z = Counter()
                    for x,v in a.items():
                        for y,w in b.items():
                            z[tuple(sorted(x+y))] += v*w
                    a = z
            return a
        ans = parse(0)
        order = sorted(ans,key=lambda x:(-len(x),x))
        return ['*'.join([str(ans[x]),*x]) for x in order if ans[x]]
