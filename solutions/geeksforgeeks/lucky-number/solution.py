class Solution:
    def isLuckyOrNot(self, n):
        a = list(map(int,str(n)))
        seen = set()
        for i in range(len(a)):
            p = 1
            for x in a[i:]:
                p *= x
                if p in seen:
                    return False
                seen.add(p)
        return True
