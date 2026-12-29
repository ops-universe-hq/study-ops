class Solution:
    def findLexSmallestString(self,s,a,b):
        seen={s}
        stack=[s]
        while stack:
            x=stack.pop()
            y=list(x)
            for i in range(1,len(y),2): y[i]=str((int(y[i])+a)%10)
            for v in (''.join(y),x[-b:]+x[:-b]):
                if v not in seen:
                    seen.add(v)
                    stack.append(v)
        return min(seen)
