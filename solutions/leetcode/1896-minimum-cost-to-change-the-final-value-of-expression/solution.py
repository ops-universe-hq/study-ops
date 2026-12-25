class Solution:
    def minOperationsToFlip(self, expression):
        vals,ops = [],[]
        for c in expression:
            if c in '(&|':
                ops.append(c)
                continue
            if c==')':
                ops.pop()
                a,b = vals.pop()
            else:
                a,b = int(c),1-int(c)
            if ops and ops[-1]!='(':
                x,y = vals.pop()
                op = ops.pop()
                if op=='&':
                    a,b = min(x,a),min(y+b,1+min(y,b))
                else:
                    a,b = min(x+a,1+min(x,a)),min(y,b)
            vals.append((a,b))
        return max(vals[0])
