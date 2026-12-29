class Solution:
    def maximumBobPoints(self, numArrows, aliceArrows):
        best = -1
        for mask in range(1<<11):
            arrows = [0]*12
            left = numArrows
            score = 0
            for i in range(1,12):
                if mask>>(i-1)&1:
                    arrows[i] = aliceArrows[i]+1
                    left -= arrows[i]
                    score += i
            if left>=0 and score>best:
                best = score
                arrows[0] = left
                answer = arrows
        return answer
