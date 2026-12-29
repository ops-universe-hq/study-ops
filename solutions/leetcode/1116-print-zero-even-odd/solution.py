class ZeroEvenOdd:
    def __init__(self,n):
        from threading import Semaphore
        self.n=n
        self.z=Semaphore(1)
        self.s=[Semaphore(0),Semaphore(0)]
    def zero(self,printNumber):
        for i in range(1,self.n+1):
            self.z.acquire()
            printNumber(0)
            self.s[i%2].release()
    def even(self,printNumber):
        for i in range(2,self.n+1,2):
            self.s[0].acquire()
            printNumber(i)
            self.z.release()
    def odd(self,printNumber):
        for i in range(1,self.n+1,2):
            self.s[1].acquire()
            printNumber(i)
            self.z.release()
