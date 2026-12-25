class Solution:
    def kMirror(self, k, n):
        total = 0
        base = 1
        while n:
            for odd in (1,0):
                for i in range(base,base*10):
                    s = str(i)
                    v = int(s+s[::-1][odd:])
                    x = v
                    rev = 0
                    while x:
                        rev = rev*k+x%k
                        x //= k
                    if rev==v:
                        total += v
                        n -= 1
                        if not n:
                            return total
            base *= 10
        return total
