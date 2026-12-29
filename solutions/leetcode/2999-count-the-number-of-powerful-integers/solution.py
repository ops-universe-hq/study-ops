class Solution:
    def numberOfPowerfulInt(self, start, finish, limit, s):
        def count(n):
            t = str(n)
            if len(t)<len(s):
                return 0
            p = t[:-len(s)]
            total = 0
            for i,c in enumerate(p):
                d = int(c)
                total += min(d,limit+1)*(limit+1)**(len(p)-i-1)
                if d>limit:
                    return total
            return total+int(t[-len(s):]>=s)
        return count(finish)-count(start-1)
