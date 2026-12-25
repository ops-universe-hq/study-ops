class Solution:
    def __init__(self, n, blacklist):
        self.m = n-len(blacklist)
        self.mapping = {}
        blocked = set(blacklist)
        x = self.m
        for b in blacklist:
            if b<self.m:
                while x in blocked:
                    x += 1
                self.mapping[b] = x
                x += 1

    def pick(self):
        from random import randrange
        i = randrange(self.m)
        return self.mapping.get(i,i)
