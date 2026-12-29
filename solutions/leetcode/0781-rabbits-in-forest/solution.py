class Solution:
    def numRabbits(self,answers):
        from collections import Counter
        counts=Counter(answers)
        return sum(((n+k)//(k+1))*(k+1) for k,n in counts.items())
