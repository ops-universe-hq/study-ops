class CombinationIterator:
    def __init__(self,characters,combinationLength):
        from itertools import combinations
        self.it=combinations(characters,combinationLength)
        self.val=next(self.it,None)
    def next(self):
        result=''.join(self.val)
        self.val=next(self.it,None)
        return result
    def hasNext(self):
        return self.val is not None
