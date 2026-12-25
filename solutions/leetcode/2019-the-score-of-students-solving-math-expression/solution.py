class Solution:
    def scoreOfStudents(self, s, answers):
        from functools import cache
        right = sum(self.product(p) for p in s.split('+'))
        @cache
        def vals(i,j):
            if i==j:
                return {int(s[i])}
            out = set()
            for k in range(i+1,j,2):
                for a in vals(i,k-1):
                    for b in vals(k+1,j):
                        x = a+b if s[k]=='+' else a*b
                        if x<=1000:
                            out.add(x)
            return out
        possible = vals(0,len(s)-1)
        return sum(5 if a==right else 2 if a in possible else 0 for a in answers)

    def product(self, part):
        from math import prod
        return prod(map(int,part.split('*')))
