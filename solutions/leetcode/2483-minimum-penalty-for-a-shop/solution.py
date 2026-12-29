class Solution:
    def bestClosingTime(self, customers):
        score = best = hour = 0
        for i,c in enumerate(customers,1):
            score += 1 if c=='Y' else -1
            if score>best:
                hour,best = i,score
        return hour
