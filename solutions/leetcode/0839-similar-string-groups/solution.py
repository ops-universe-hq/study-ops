class Solution:
    def numSimilarGroups(self, strs):
        words = set(strs)
        def similar(a,b):
            diff = 0
            for x,y in zip(a,b):
                if x!=y:
                    diff += 1
                    if diff>2:
                        return False
            return True
        ans = 0
        while words:
            q = [words.pop()]
            ans += 1
            for a in q:
                near = [b for b in words if similar(a,b)]
                words.difference_update(near)
                q.extend(near)
        return ans
