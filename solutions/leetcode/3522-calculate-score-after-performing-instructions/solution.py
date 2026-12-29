class Solution:
    def calculateScore(self, instructions, values):
        seen = set()
        i = score = 0
        while 0<=i<len(values) and i not in seen:
            seen.add(i)
            if instructions[i]=='jump':
                i += values[i]
            else:
                score += values[i]
                i += 1
        return score
