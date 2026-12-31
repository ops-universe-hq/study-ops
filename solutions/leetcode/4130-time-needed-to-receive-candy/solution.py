class Solution:
    def candyDistribution(self, numAdults, numChildren):
        return 5*min(numChildren//8,(numChildren+numAdults)//12)
