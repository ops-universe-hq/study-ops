class Solution:
    def minimumRemoval(self, beans):
        beans.sort()
        return sum(beans)-max(v*(len(beans)-i) for i,v in enumerate(beans))
