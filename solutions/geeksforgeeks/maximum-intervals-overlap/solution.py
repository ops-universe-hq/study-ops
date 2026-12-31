class Solution:
    def findMaxGuests(self, entry, exit):
        entry.sort()
        exit.sort()
        j = best = 0
        for i,t in enumerate(entry,1):
            while exit[j]<t:
                j += 1
            if i-j>best:
                best,when = i-j,t
        return [best,when]
