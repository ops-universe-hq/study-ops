class Solution:
    def substringXorQueries(self, s, queries):
        need = {a^b for a,b in queries}
        found = {}
        for i,c in enumerate(s):
            if c=='0':
                found.setdefault(0,[i,i])
                continue
            x = 0
            for j in range(i,min(i+30,len(s))):
                x = x*2+int(s[j])
                if x in need:
                    found.setdefault(x,[i,j])
        return [found.get(a^b,[-1,-1]) for a,b in queries]
