class Solution:
    def numberOfComponents(self, properties, k):
        sets = list(map(set,properties))
        parent = list(range(len(sets)))
        def find(i):
            while parent[i]!=i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i
        for i,a in enumerate(sets):
            for j in range(i):
                if len(a&sets[j])>=k:
                    parent[find(i)] = find(j)
        return len({find(i) for i in parent})
