class Solution:
    def strongPasswordChecker(self, password):
        from itertools import groupby
        n = len(password)
        missing = sum(not any(map(f,password)) for f in (str.isupper,str.islower,str.isdigit))
        if n<6:
            return max(6-n,missing)
        runs = [len(list(g)) for _,g in groupby(password)]
        runs = [r for r in runs if r>=3]
        need = sum(r//3 for r in runs)
        remove = left = max(0,n-20)
        for cost in (1,2):
            used = min(left//cost,sum(r%3==cost-1 for r in runs))
            left -= used*cost
            need -= used
        return remove+max(missing,need-left//3)
