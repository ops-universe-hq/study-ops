class Solution:
    def parseBoolExpr(self, expression):
        stack = []
        for c in expression:
            if c in ',(':
                continue
            if c!=')':
                stack.append(c)
                continue
            vals = set()
            while stack[-1] in 'tf':
                vals.add(stack.pop())
            op = stack.pop()
            if op=='!':
                ans = 'f' in vals
            elif op=='&':
                ans = 'f' not in vals
            else:
                ans = 't' in vals
            stack.append('t' if ans else 'f')
        return stack[0]=='t'
