class Solution:
    def minNumber(self, p):
        out = []
        stack = []
        for i,c in enumerate(p+'I',1):
            stack.append(str(i))
            if c=='I':
                out.extend(reversed(stack))
                stack.clear()
        return ''.join(out)
