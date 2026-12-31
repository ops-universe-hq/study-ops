class Solution:
    def relativeSort(self, a, b):
        rank = {}
        for i,x in enumerate(b):
            rank.setdefault(x,i)
        a.sort(key=lambda x:(rank.get(x,len(b)),x))
