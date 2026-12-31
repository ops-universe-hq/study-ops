class Solution:
    def formCoils(self, n):
        m = 4*n
        a = list(range(1,m*m+1,m))
        sign = 1
        for k in range(m-2,0,-2):
            for step in (sign,-sign*m):
                for _ in range(k):
                    a.append(a[-1]+step)
            sign *= -1
        return [a,[m*m+1-x for x in a]]
