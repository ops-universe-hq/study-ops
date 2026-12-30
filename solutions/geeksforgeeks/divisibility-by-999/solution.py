class Solution:
    def isDivisible999(self, n):
        r = 0
        for i in range(len(n),0,-3):
            r += int(n[max(0,i-3):i])
            if r>=999:
                r -= 999
        return r==0
