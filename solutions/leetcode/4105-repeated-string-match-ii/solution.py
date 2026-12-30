class Solution:
    def repeatedStringMatch(self,a,b,x,y):
        m,n=len(a),len(b)
        if n*y>m*x: return False
        t=min(n*y,lcm(m,n))
        i=(a*(t//m+2)).find(b*(t//n))
        return 0<=i<=m*x-n*y
