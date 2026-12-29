class DiningPhilosophers:
    def __init__(self):
        from threading import Lock
        self.locks=[Lock() for _ in range(5)]
    def wantsToEat(self,philosopher,pickLeftFork,pickRightFork,eat,putLeftFork,putRightFork):
        a,b=sorted((philosopher,(philosopher+1)%5))
        with self.locks[a],self.locks[b]:
            pickLeftFork()
            pickRightFork()
            eat()
            putLeftFork()
            putRightFork()
