class Solution:
    def missingRolls(self, rolls, mean, n):
        total = mean*(len(rolls)+n)-sum(rolls)
        if not n<=total<=6*n:
            return []
        base,extra = divmod(total,n)
        return [base+1]*extra + [base]*(n-extra)
