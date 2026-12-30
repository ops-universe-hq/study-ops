class Solution:
    def nextDate(self, date):
        from itertools import permutations
        d,m,y = date.split()
        best = '99999999'
        for a,b,c,e in set(permutations(d+m+y,4)):
            year = a+b+c+e
            if year<y or year>best[:4]:
                continue
            rest = d+m+y
            for x in year:
                rest = rest.replace(x,'',1)
            for u,v,w,z in permutations(rest):
                key = year+u+v+w+z
                if '01'<=u+v<='12' and '01'<=w+z<='30' and y+m+d<key<best:
                    best = key
        return '-1' if best=='99999999' else best[6:]+' '+best[4:6]+' '+best[:4]
