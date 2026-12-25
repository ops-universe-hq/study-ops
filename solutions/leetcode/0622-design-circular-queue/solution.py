class MyCircularQueue:
    def __init__(self, k):
        self.a = [0] * k
        self.front = self.size = 0

    def enQueue(self, value):
        if self.isFull():
            return False
        self.a[(self.front + self.size) % len(self.a)] = value
        self.size += 1
        return True

    def deQueue(self):
        if self.isEmpty():
            return False
        self.front = (self.front + 1) % len(self.a)
        self.size -= 1
        return True

    def Front(self):
        return -1 if self.isEmpty() else self.a[self.front]

    def Rear(self):
        return -1 if self.isEmpty() else self.a[(self.front + self.size - 1) % len(self.a)]

    def isEmpty(self):
        return self.size == 0

    def isFull(self):
        return self.size == len(self.a)
