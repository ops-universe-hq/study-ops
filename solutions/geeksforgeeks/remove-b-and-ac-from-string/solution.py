class Solution:
    def stringFilter(self, s):
        stack = []
        for c in s:
            if c=='b':
                continue
            if c=='c' and stack and stack[-1]=='a':
                stack.pop()
            else:
                stack.append(c)
        return ''.join(stack)
