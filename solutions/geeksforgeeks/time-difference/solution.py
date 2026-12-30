class Solution:
    def timeGap(self, st, et):
        def seconds(t):
            h,m,s = map(int,t.split(':'))
            return 3600*h+60*m+s
        h,r = divmod((seconds(et)-seconds(st))%86400,3600)
        return f'{h:02}:{r//60:02}:{r%60:02}'
