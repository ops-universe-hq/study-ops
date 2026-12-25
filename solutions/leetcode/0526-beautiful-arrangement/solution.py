class Solution:
    def countArrangement(self, n: int) -> int:
        from functools import cache
        @cache
        def dfs(mask):
            pos=mask.bit_count()+1
            if pos>n:return 1
            return sum(dfs(mask|(1<<(x-1))) for x in range(1,n+1) if not mask>>(x-1)&1 and (x%pos==0 or pos%x==0))
        return dfs(0)
