class Solution:
    def minimumOperations(self, num):
        best = len(num)-num.count('0')
        for a,b in ('00','25','50','75'):
            j = num.rfind(b)
            if j>0:
                i = num.rfind(a,0,j)
                if i>=0:
                    best = min(best,len(num)-i-2)
        return best
