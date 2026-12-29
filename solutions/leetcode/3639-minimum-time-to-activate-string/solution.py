class Solution:
    def minTime(self, s, order, k):
        n = len(s)
        active = n*(n+1)//2
        if active<k:
            return -1
        length = [0]*(n+2)
        for t in range(n-1,-1,-1):
            i = order[t]+1
            a,b = length[i-1],length[i+1]
            active -= (a+1)*(b+1)
            if active<k:
                return t
            length[i-a] = length[i+b] = a+b+1
        return 0
