class Bitset:
    def __init__(self, size):
        self.bits = [0]*size
        self.inverted = 0
        self.ones = 0

    def fix(self, idx):
        if self.bits[idx]==self.inverted:
            self.bits[idx] ^= 1
            self.ones += 1

    def unfix(self, idx):
        if self.bits[idx]!=self.inverted:
            self.bits[idx] ^= 1
            self.ones -= 1

    def flip(self):
        self.inverted ^= 1
        self.ones = len(self.bits)-self.ones

    def all(self):
        return self.ones==len(self.bits)

    def one(self):
        return self.ones>0

    def count(self):
        return self.ones

    def toString(self):
        return ''.join(str(x^self.inverted) for x in self.bits)
