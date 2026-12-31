class Solution:
    def arrangeString(self, s, x, y):
        a = s.count('0')
        b = len(s)-a
        out = []
        while a and b:
            i,j = min(a,x),min(b,y)
            out.append('0'*i+'1'*j)
            a -= i
            b -= j
        return ''.join(out)+'0'*a+'1'*b
