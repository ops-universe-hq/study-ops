class Solution:
    def calculateFraction(self, a, b):
        q,r = divmod(a,b)
        if not r:
            return str(q)
        digits = []
        seen = {}
        while r and r not in seen:
            seen[r] = len(digits)
            d,r = divmod(r*10,b)
            digits.append(str(d))
        if r:
            digits.insert(seen[r],'(')
            digits.append(')')
        return str(q)+'.'+''.join(digits)
