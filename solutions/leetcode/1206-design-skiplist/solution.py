class Skiplist:
    def __init__(self):
        self.head = [-1,[None]*20]

    def path(self, x):
        prev = [None]*20
        p = self.head
        for i in range(19,-1,-1):
            while p[1][i] and p[1][i][0]<x:
                p = p[1][i]
            prev[i] = p
        return prev

    def search(self, target):
        node = self.path(target)[0][1][0]
        return node is not None and node[0]==target

    def add(self, num):
        import random
        prev = self.path(num)
        node = [num,[]]
        for i,p in enumerate(prev):
            node[1].append(p[1][i])
            p[1][i] = node
            if random.getrandbits(1):
                break

    def erase(self, num):
        prev = self.path(num)
        node = prev[0][1][0]
        if not node or node[0]!=num:
            return False
        for i,nxt in enumerate(node[1]):
            prev[i][1][i] = nxt
        return True
