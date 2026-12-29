class Solution:
    def isValid(self,s):
        stack=[]
        for c in s:
            if c=='c':
                if stack[-2:]!=['a','b']: return False
                del stack[-2:]
            else: stack.append(c)
        return not stack
