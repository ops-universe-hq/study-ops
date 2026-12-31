class Solution:
    def solve(self, n, s):
        active = set()
        rejected = set()
        for c in s:
            if c in active:
                active.remove(c)
            elif c not in rejected:
                if len(active)<n:
                    active.add(c)
                else:
                    rejected.add(c)
        return len(rejected)
