class Bucket:
    def __init__(self, count):
        self.count = count
        self.keys = set()
        self.prev = self.next = self

    def after(self, count):
        b = Bucket(count)
        b.prev, b.next = self, self.next
        self.next.prev = b
        self.next = b
        return b

class AllOne:
    def __init__(self):
        self.root = Bucket(0)
        self.where = {}

    def move(self, key, old, new):
        if new is not self.root:
            new.keys.add(key)
            self.where[key] = new
        else:
            del self.where[key]
        if old is not self.root:
            old.keys.remove(key)
            if not old.keys:
                old.prev.next = old.next
                old.next.prev = old.prev

    def inc(self, key):
        b = self.where.get(key, self.root)
        target = b.count + 1
        self.move(key, b, b.next if b.next.count == target else b.after(target))

    def dec(self, key):
        b = self.where[key]
        target = b.count - 1
        self.move(key, b, b.prev if b.prev.count == target else b.prev.after(target))

    def getMaxKey(self):
        return next(iter(self.root.prev.keys), "")

    def getMinKey(self):
        return next(iter(self.root.next.keys), "")
