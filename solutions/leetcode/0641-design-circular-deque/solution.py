class MyCircularDeque:
    def __init__(self,k):
        from collections import deque
        self.q=deque()
        self.k=k
    def insertFront(self,value):
        if self.isFull(): return False
        self.q.appendleft(value)
        return True
    def insertLast(self,value):
        if self.isFull(): return False
        self.q.append(value)
        return True
    def deleteFront(self):
        if not self.q: return False
        self.q.popleft()
        return True
    def deleteLast(self):
        if not self.q: return False
        self.q.pop()
        return True
    def getFront(self):
        return self.q[0] if self.q else -1
    def getRear(self):
        return self.q[-1] if self.q else -1
    def isEmpty(self):
        return not self.q
    def isFull(self):
        return len(self.q)==self.k
