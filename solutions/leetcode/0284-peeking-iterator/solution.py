class PeekingIterator:
    def __init__(self,iterator):
        self.it=iterator
        self.buf=iterator.next() if iterator.hasNext() else None
    def peek(self):
        return self.buf
    def next(self):
        result=self.buf
        self.buf=self.it.next() if self.it.hasNext() else None
        return result
    def hasNext(self):
        return self.buf is not None
