class Solution:
    def secondsToRemoveOccurrences(self, s):
        zeros = seconds = 0
        for x in s:
            if x=='0':
                zeros += 1
            elif zeros:
                seconds = max(seconds+1,zeros)
        return seconds
