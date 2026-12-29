class Solution:
    def distributeCandies(self, n, limit):
        def ways(x):
            return (x+2)*(x+1)//2 if x>=0 else 0
        step = limit+1
        return ways(n)-3*ways(n-step)+3*ways(n-2*step)-ways(n-3*step)
