from collections import deque

class StreamChecker:
    def __init__(self, words):
        self.root = {}
        self.history = deque(maxlen=max(map(len, words)))
        for word in words:
            node = self.root
            for c in reversed(word):
                node = node.setdefault(c, {})
            node[None] = True

    def query(self, letter):
        self.history.appendleft(letter)
        node = self.root
        for c in self.history:
            if c not in node:
                return False
            node = node[c]
            if None in node:
                return True
        return False
