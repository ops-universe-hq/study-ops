class ExamTracker:
    def __init__(self):
        self.times = []
        self.prefix = [0]

    def record(self, time, score):
        self.times.append(time)
        self.prefix.append(self.prefix[-1]+score)

    def totalScore(self, startTime, endTime):
        from bisect import bisect_left,bisect_right
        return self.prefix[bisect_right(self.times,endTime)]-self.prefix[bisect_left(self.times,startTime)]
