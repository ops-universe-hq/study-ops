class Solution:
    def totalElements(self, arr):
        last = {}
        left = best = 0
        for i,x in enumerate(arr):
            last[x] = i
            if len(last)>2:
                left = last.pop(min(last,key=last.get))+1
            best = max(best,i-left+1)
        return best
