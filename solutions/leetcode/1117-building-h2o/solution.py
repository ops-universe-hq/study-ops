class H2O:
    def __init__(self):
        from threading import Semaphore
        self.h=Semaphore(2)
        self.o=Semaphore(0)
        self.lock=Semaphore(1)
    def hydrogen(self,releaseHydrogen):
        self.h.acquire()
        releaseHydrogen()
        self.o.release()
    def oxygen(self,releaseOxygen):
        with self.lock:
            self.o.acquire()
            self.o.acquire()
        releaseOxygen()
        self.h.release()
        self.h.release()
