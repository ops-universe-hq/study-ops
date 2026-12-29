class Solution:
    def qInsertion(self, arr):
        from queue import Queue
        q = Queue()
        for x in arr:
            q.put(x)
        return q
