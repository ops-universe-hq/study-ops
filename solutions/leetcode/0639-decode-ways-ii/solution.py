class Solution:
    def numDecodings(self, s):
        a,b,last = 0,1,'0'
        for c in s:
            one = 9 if c=='*' else int(c!='0')
            if c=='*':
                two = {'1':9,'2':6,'*':15}.get(last,0)
            else:
                two = int(last in '1*')+int(last in '2*' and c<='6')
            a,b,last = b,(b*one+a*two)%1000000007,c
        return b
