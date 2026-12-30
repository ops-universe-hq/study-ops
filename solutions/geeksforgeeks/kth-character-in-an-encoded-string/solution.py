class Solution:
    def decodeIt(self, s, k):
        n = 0
        for i,c in enumerate(s):
            n = n*int(c) if c.isdigit() else n+1
            if n>=k:
                break
        for c in reversed(s[:i+1]):
            if c.isdigit():
                n //= int(c)
                k = (k-1)%n+1
            elif n==k:
                return c
            else:
                n -= 1
