class Solution:
    def maxStudents(self, seats):
        dp = {0:0}
        for row in seats:
            free = sum(1<<i for i,c in enumerate(row) if c=='.')
            nxt = {}
            mask = free
            while True:
                if not mask&(mask<<1):
                    bad = mask<<1|mask>>1
                    best = max(v for k,v in dp.items() if not k&bad)
                    nxt[mask] = best+mask.bit_count()
                if not mask:
                    break
                mask = (mask-1)&free
            dp = nxt
        return max(dp.values())
