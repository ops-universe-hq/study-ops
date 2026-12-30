class Solution:
    def countingSort(self, names, marks):
        buckets = [[] for _ in range(max(marks)+1)]
        for name,m in zip(names,marks):
            buckets[m].append(name)
        i = 0
        for m,bucket in enumerate(buckets):
            for name in bucket:
                names[i],marks[i] = name,m
                i += 1
        return [names,marks]
