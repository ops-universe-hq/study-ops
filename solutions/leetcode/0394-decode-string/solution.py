class Solution:
    def decodeString(self, s):
        a=''
        stack=[]
        n=0
        for c in s:
            if c.isdigit(): n=n*10+int(c)
            elif c=='[':
                stack.append((a,n))
                a,n='',0
            elif c==']':
                p,k=stack.pop()
                a=p+a*k
            else: a+=c
        return a
