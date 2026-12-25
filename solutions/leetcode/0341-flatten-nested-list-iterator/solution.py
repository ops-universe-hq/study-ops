class NestedIterator:
    def __init__(self,nestedList):
        self.stack=nestedList[::-1]
    def next(self):
        self.hasNext()
        return self.stack.pop().getInteger()
    def hasNext(self):
        while self.stack and not self.stack[-1].isInteger():
            self.stack.extend(reversed(self.stack.pop().getList()))
        return bool(self.stack)
