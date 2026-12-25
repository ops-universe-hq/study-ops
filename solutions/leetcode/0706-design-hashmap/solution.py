class MyHashMap:
    def __init__(self):
        self.buckets = [[] for _ in range(1009)]

    def put(self, key, value):
        bucket = self.buckets[key % 1009]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key):
        for k, v in self.buckets[key % 1009]:
            if k == key:
                return v
        return -1

    def remove(self, key):
        bucket = self.buckets[key % 1009]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return
