class MobileDirectory:
    def __init__(self):
        self.buckets = [{} for _ in range(20)]
        self.size = 0
    def bucket(self, key):
        return self.buckets[hash(key)%len(self.buckets)]
    def put(self, mobileNumber, name):
        b = self.bucket(mobileNumber)
        self.size += mobileNumber not in b
        b[mobileNumber] = name
        if 4*self.size >= 3*len(self.buckets):
            old = self.buckets
            self.buckets = [{} for _ in range(2*len(old))]
            for row in old:
                for k,v in row.items():
                    self.bucket(k)[k] = v
    def get(self, mobileNumber):
        return self.bucket(mobileNumber).get(mobileNumber,'-1')
    def remove(self, mobileNumber):
        self.size -= self.bucket(mobileNumber).pop(mobileNumber,None) is not None
