class MKAverage:
    def __init__(self, m, k):
        from sortedcontainers import SortedList
        from collections import deque
        self.m,self.k = m,k
        self.q = deque()
        self.s = SortedList()
        self.total = 0

    def addElement(self, num):
        s,k,m = self.s,self.k,self.m
        self.q.append(num)
        if len(s)<m:
            s.add(num)
            if len(s)==m:
                self.total = sum(s[k:m-k])
            return
        old = self.q.popleft()
        self.total -= max(s[k],min(old,s[m-k-1]))
        s.remove(old)
        self.total += max(s[k-1],min(num,s[m-k-1]))
        s.add(num)

    def calculateMKAverage(self):
        if len(self.s)<self.m:
            return -1
        return self.total//(self.m-2*self.k)
