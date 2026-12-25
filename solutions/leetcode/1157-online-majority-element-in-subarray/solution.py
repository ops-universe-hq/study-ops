class MajorityChecker:
    def __init__(self, arr):
        from collections import defaultdict
        self.pos = defaultdict(list)
        for i,x in enumerate(arr):
            self.pos[x].append(i)
        self.keys = sorted(self.pos,key=lambda x:-len(self.pos[x]))

    def query(self, left, right, threshold):
        from bisect import bisect_left
        for x in self.keys:
            p = self.pos[x]
            if len(p)<threshold:
                break
            i = bisect_left(p,left)+threshold-1
            if i<len(p) and p[i]<=right:
                return x
        return -1
