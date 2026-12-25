class MyCalendarThree:
    def __init__(self):
        from collections import Counter
        self.diff = Counter()

    def book(self, startTime, endTime):
        self.diff[startTime] += 1
        self.diff[endTime] -= 1
        active = peak = 0
        for time in sorted(self.diff):
            active += self.diff[time]
            peak = max(peak,active)
        return peak
