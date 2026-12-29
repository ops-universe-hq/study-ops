class Solution:
    def garbageCollection(self, garbage, travel):
        distance = total = 0
        last = {}
        for i,items in enumerate(garbage):
            if i:
                distance += travel[i-1]
            total += len(items)
            for x in items:
                last[x] = distance
        return total+sum(last.values())
