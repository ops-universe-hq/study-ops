class Solution:
    def minRemoveToMakeValid(self, s):
        out = list(s)
        stack = []
        for i,c in enumerate(s):
            if c == '(':
                stack.append(i)
            elif c == ')':
                if stack:
                    stack.pop()
                else:
                    out[i] = ''
        for i in stack:
            out[i] = ''
        return ''.join(out)
