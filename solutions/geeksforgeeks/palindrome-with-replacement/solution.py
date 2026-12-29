class Solution:
    def minimumSum(self, s):
        prev = None
        cost = 0
        for i in range((len(s)+1)//2):
            a,b = s[i],s[-i-1]
            if a == '?':
                a = b
            if a == '?':
                continue
            if b != '?' and a != b:
                return -1
            if prev is not None:
                cost += abs(ord(a)-prev)
            prev = ord(a)
        return 2*cost
