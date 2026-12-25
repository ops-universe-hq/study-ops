class Solution:
    def candy(self, ratings):
        n = len(ratings)
        amounts = [1]*n
        for i in range(1,n):
            if ratings[i] > ratings[i-1]:
                amounts[i] = amounts[i-1]+1
        for i in range(n-2,-1,-1):
            if ratings[i] > ratings[i+1]:
                amounts[i] = max(amounts[i],amounts[i+1]+1)
        return sum(amounts)
