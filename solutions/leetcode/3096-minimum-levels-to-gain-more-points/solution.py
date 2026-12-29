class Solution:
    def minimumLevels(self, possible):
        total = 2*sum(possible)-len(possible)
        score = 0
        for i,x in enumerate(possible[:-1],1):
            score += 2*x-1
            if score*2>total:
                return i
        return -1
