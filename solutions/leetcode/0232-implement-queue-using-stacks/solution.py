class MyQueue:
    def __init__(self):
        self.ins = []
        self.outs = []

    def push(self, x: int) -> None:
        self.ins.append(x)

    def _move(self):
        if not self.outs:
            while self.ins:
                self.outs.append(self.ins.pop())

    def pop(self) -> int:
        self._move()
        return self.outs.pop()

    def peek(self) -> int:
        self._move()
        return self.outs[-1]

    def empty(self) -> bool:
        return not self.ins and not self.outs
